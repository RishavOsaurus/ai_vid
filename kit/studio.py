#!/usr/bin/env python3
"""One command for the whole video. Usage: python kit/studio.py STEP my-video [options]
Reads scripts/my-video.txt, works in work/my-video and puts finished files in videos/my-video.
Steps: voice  align  list  check  render  finish  all"""
import sys,os,re,json,subprocess,shutil,shlex,hashlib,inspect,argparse,math,wave
from concurrent.futures import ProcessPoolExecutor
KIT=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(KIT);sys.path.insert(0,KIT)
FPS=30
def cfg():return json.load(open(os.path.join(ROOT,'config.json'),encoding='utf-8'))
def script(d):return os.path.join(ROOT,'scripts',os.path.basename(os.path.abspath(d))+'.txt')  # work/<name> uses scripts/<name>.txt
def die(m):raise SystemExit('ERROR: '+m)
def run(a,**k):
    r=subprocess.run(a,**k)
    if r.returncode:die('command failed: '+' '.join(map(str,a))[:300])
    return r
def audio(d):
    for e in('mp3','wav','m4a','ogg','flac'):
        p=os.path.join(d,'voice.'+e)
        if os.path.exists(p) and os.path.getsize(p)>2000:return p
    return None
def dur(p):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],text=True))
def sentences(d):
    t=open(script(d),encoding='utf-8-sig').read().replace('\u2019',"'").replace('\u201c','"').replace('\u201d','"')
    return [s for p in t.split('\n') if p.strip() for s in re.split(r'(?<=[.?!])["\']?\s+(?=[A-Z"0-9])',p.strip()) if s.strip()]
# ---- voice
def voice(d,force=False):
    if audio(d) and not force:print('voice: using existing',audio(d));return
    c=cfg()['tts'];out=os.path.join(d,'voice.'+c.get('format','mp3'))
    v=dict(text_file=script(d),out=os.path.abspath(out),voice=c['voice'],rate=c.get('rate','+0%'))
    cmd=[x.format(**v) for x in shlex.split(c['command'])];cmd[0]=shutil.which(cmd[0]) or shutil.which(cmd[0],path=os.path.dirname(sys.executable)) or cmd[0]
    if not shutil.which(cmd[0]):die(f'cannot find the TTS program "{cmd[0]}". Fix tts.command in config.json, or save your own audio as voice.mp3 in the video folder')
    print('voice:',' '.join(cmd));run(cmd)
    if not os.path.exists(out) or os.path.getsize(out)<2000:die('the TTS command finished but made no audio at '+out)
    print('voice:',out,round(dur(out),1),'seconds')
# ---- align sentences to pauses in the audio
def align(d):
    a=audio(d) or die('no voice file. Run the voice step or save your audio as voice.mp3');S_=sentences(d);D=dur(a)
    mx=re.search(r'mean_volume: ([-\d.]+)',subprocess.run(['ffmpeg','-i',a,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr)
    best=None
    for th in sorted({-38,round(float(mx[1])-17) if mx else -38,-45,-32}):
        log=subprocess.run(['ffmpeg','-i',a,'-af',f'silencedetect=n={th}dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
        st=[float(x) for x in re.findall(r'silence_start: ([-\d.]+)',log)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
        if len(en)<len(st):en.append(D)
        r=_dp(S_,list(zip(st,en)),D)
        if r and(best is None or r[0]<best[0]):best=(*r,th)
    if not best:die('could not match the script to the audio. Is the script exactly what was spoken?')
    cost,out,th=best;bad=[o for o in out if abs(o.pop('ratio')-1)>.4 and o['t1']-o['t0']>2]
    json.dump(dict(duration=round(D,3),sentences=out),open(os.path.join(d,'timing.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False)
    print(f'align: {len(out)} sentences over {D:.1f}s (threshold {th} dB, score {cost/len(out):.2f}; under 1.5 is good)')
    for o in bad:print('  CHECK timing of sentence',o['i'],o['t0'],o['t1'],o['text'][:70])
def _dp(S_,gaps,D):
    n=len(S_);start=next((b for a,b in gaps if a<.05),0.);end=next((a for a,b in gaps if b>D-.35 and a>D-4),D)
    G=[(a,b) for a,b in gaps if a>start+.3 and b<end-.05];ln=lambda s:len(re.sub(r'\d{4}','nineteen eightyseven',s));tot=sum(map(ln,S_))
    if len(G)<n-1:return None
    big=sorted((b-a for a,b in G),reverse=True)[:max(1,n-1)];typ=big[len(big)//2];r=max(.02,((end-start)-typ*(n-1))/tot);lim=typ*.85
    B=[{} for _ in range(n)]
    for i in range(n):
        prev={-1:(0,None)} if i==0 else B[i-1]
        if not prev:return None
        for j in(range(len(G)) if i<n-1 else [len(G)]):
            e=G[j][0] if j<len(G) else end;pen=0 if j==len(G) else max(0,lim-(G[j][1]-G[j][0]))*40
            for pj,(c0,_) in prev.items():
                if pj>=j:continue
                s=start if pj<0 else G[pj][1];ex=ln(S_[i])*r+.25;du=e-s
                if du<=0 or du>ex*2.2+1.5:continue
                c=c0+((du-ex)/(.12*ex+.25))**2+pen+sum(3 for k in range(pj+1,min(j,len(G))) if G[k][1]-G[k][0]>lim)
                if j not in B[i] or c<B[i][j][0]:B[i][j]=(c,pj)
        if len(B[i])>160:B[i]=dict(sorted(B[i].items(),key=lambda x:x[1][0])[:160])
    j=len(G)
    if j not in B[-1]:return None
    cost=B[-1][j][0];seq=[]
    for i in range(n-1,-1,-1):seq.append(j);j=B[i][j][1]
    seq.reverse();out=[]
    for i,j in enumerate(seq):
        s=start if i==0 else G[seq[i-1]][1];e=G[j][0] if j<len(G) else end
        out.append(dict(i=i,t0=round(s,2),t1=round(e,2),text=S_[i],ratio=(e-s)/(ln(S_[i])*r+.25)))
    return cost,out
# ---- drawing
_VG=None
def load(d):
    os.environ['VIDEO_DIR']=os.path.abspath(d);sys.path.insert(0,os.path.abspath(d))
    if not os.path.exists(os.path.join(d,'timing.json')):die('no timing.json. Run align first')
    if not os.path.exists(os.path.join(d,'shots.py')):die('no shots.py. Claude writes this from kit/SHOT_GUIDE.md')
    import shots,film;return film
def draw(F,q,T,fade=True):
    import cairo;global _VG
    E=F.E
    if _VG is None:_VG=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080);E.vignette(cairo.Context(_VG),.42)
    t=T-q['t0'];D=q['t1']-q['t0'];o=F.design(q['t0']);s=lambda i:F.DT[i]['t0']-o;x,y=q['f'];z=E.lerp(*q['z'],t/D);bz=1+(z-1)*(.55-q['d']) if z>1 else 1
    u=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(u)
    c.save();c.translate(x,y);c.scale(bz,bz);c.translate(-x,-y);c.set_source_surface(F.bgsurf(*q['bg']),-120,-67);c.get_source().set_filter(cairo.FILTER_BILINEAR);c.paint();c.restore()
    c.save();c.translate(x,y);c.scale(z,z);c.translate(-x,-y);g=q['fn'](c,F.design(T)-o,s);next(g);c.restore();c.save();c.set_source_surface(_VG,0,0);c.paint();c.restore();c.new_path()
    for _ in g:pass
    if fade:
        L=q['n']==len(F.SH)-1;e=q['t1']-T;f=max(max(0,1-t/.13)*.75 if q['n'] else 1-E.ease(t/.5),(1-E.ease(e/.6)) if L else max(0,1-e/.1)*.75)
        if f>0:c.identity_matrix();c.set_source_rgba(0,0,0,min(1,f));c.paint()
    return u
def check(d,only=None):
    from PIL import Image
    F=load(d);o=os.path.join(d,'check');os.makedirs(o,exist_ok=True)
    qs=[q for q in F.SH if not only or q['n'] in only]
    for q in qs:
        for fr in(0,.05,.5,.99):
            try:draw(F,q,q['t0']+(q['t1']-q['t0'])*fr)
            except Exception as e:die(f"shot {q['n']} (sentence {q['a']}) breaks at {int(fr*100)}%: {e!r}")
    for f in os.listdir(o):os.remove(os.path.join(o,f))
    for p in range(0,len(qs),12):
        for fr,nm in((.38,'early'),(.85,'late')):
            part=qs[p:p+12];sh=Image.new('RGB',(3*640,-(-len(part)//3)*360))
            for i,q in enumerate(part):
                im=Image.frombuffer('RGB',(1920,1080),bytes(draw(F,q,q['t0']+(q['t1']-q['t0'])*fr,False).get_data()),'raw','BGRX',0,1).resize((640,360));sh.paste(im,((i%3)*640,(i//3)*360))
            n=os.path.join(o,f"{p//12+1:02d}_{nm}_shots_{part[0]['n']}-{part[-1]['n']}.jpg");sh.save(n,quality=88);print('check:',n)
def key(F,q):
    h=hashlib.md5()
    for f in('engine.py','fb.py','film.py'):h.update(open(os.path.join(KIT,f),'rb').read())
    h.update(inspect.getsource(q['fn']).encode());h.update(repr((q['t0'],q['t1'],q['z'],q['f'],q['d'],q['bg'][0],q['n']==0,q['n']==len(F.SH)-1,[(x['t0'],x['t1']) for S in(F.TM,F.DT) for x in S[q['a']:q['b']+1]])).encode());return h.hexdigest()
def _seg(a):
    d,n=a;F=load(d);q=F.SH[n];o=os.path.join(d,'build',f'{n:03d}.mp4');tmp=o[:-4]+'.part.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',tmp],stdin=subprocess.PIPE)
    for i in range(round(q['t0']*FPS),round(q['t1']*FPS)):p.stdin.write(draw(F,q,max(q['t0'],i/FPS)).get_data())
    p.stdin.close()
    if p.wait():raise RuntimeError(f'ffmpeg failed on shot {n}')
    os.replace(tmp,o);open(o+'.key','w').write(key(F,q));return n
def render(d,only=None):
    F=load(d);b=os.path.join(d,'build');os.makedirs(b,exist_ok=True)
    def stale(q):
        o=os.path.join(b,f"{q['n']:03d}.mp4");return not(os.path.exists(o) and os.path.exists(o+'.key') and open(o+'.key').read()==key(F,q))
    todo=[(d,q['n']) for q in F.SH if(q['n'] in only if only else stale(q))];print(f'render: {len(todo)} of {len(F.SH)} shots need drawing',flush=True)
    if todo:
        with ProcessPoolExecutor(max(1,min(int(os.environ.get("RENDER_WORKERS",8)),(os.cpu_count() or 2)))) as ex:
            for i,n in enumerate(ex.map(_seg,todo),1):print(f'render: shot {n} done ({i}/{len(todo)})',flush=True)
def finish(d):
    import sound;F=load(d);b=os.path.join(d,'build');nm=os.path.basename(os.path.abspath(d));out=os.path.join(ROOT,'videos',nm);os.makedirs(out,exist_ok=True)
    seg=[os.path.join(b,f"{q['n']:03d}.mp4") for q in F.SH]
    for s in seg:
        if not os.path.exists(s):die('missing '+s+'. Run render first')
    L=os.path.join(b,'list.txt');open(L,'w',encoding='utf-8').write(''.join("file '%s'\n"%os.path.abspath(s).replace('\\','/').replace("'","'\\''") for s in seg))
    v=os.path.join(b,'video.mp4');run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',L,'-c','copy',v]);sx=os.path.join(b,'sfx.wav');sound.make(F,sx);D=F.END;mix=os.path.join(b,'mix.wav')
    flt=f"[0:a]aformat=channel_layouts=mono,aresample=48000,apad=whole_dur={D}[v];[1:a]aresample=48000,volume={cfg().get('sfx_volume',.42)}[s];[v][s]amix=inputs=2:duration=first:normalize=0,pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]"
    run(['ffmpeg','-y','-v','error','-i',audio(d),'-i',sx,'-filter_complex',flt,'-map','[a]','-t',str(D),mix])
    o=os.path.join(out,nm+'.mp4');run(['ffmpeg','-y','-v','error','-i',v,'-i',mix,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',o]);sound.captions(F,os.path.join(out,nm+'.srt'))
    if 'thumbnail' in dir(sys.modules['shots']):
        import cairo;from PIL import Image
        u=cairo.ImageSurface(cairo.FORMAT_RGB24,1280,720);c=cairo.Context(u);c.scale(2/3,2/3);sys.modules['shots'].thumbnail(c);Image.frombuffer('RGB',(1280,720),bytes(u.get_data()),'raw','BGRX',0,1).save(os.path.join(out,nm+'_thumbnail.jpg'),quality=94)
    run(['ffmpeg','-v','error','-i',o,'-f','null','-']);print(f'finish: {o}  {dur(o):.1f}s (voice is {dur(audio(d)):.1f}s)')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('step',choices='voice align list check render finish all'.split());p.add_argument('dir');p.add_argument('--shots',help='e.g. 3,7,10-12');p.add_argument('--force',action='store_true',help='voice: record again')
    a=p.parse_args();d=os.path.join(ROOT,'work',os.path.basename(os.path.abspath(a.dir)));only=None
    if a.shots:only={n for x in a.shots.split(',') for n in range(int(x.split('-')[0]),int(x.split('-')[-1])+1)}
    if not os.path.exists(script(d)):die('no script at '+script(d))
    if a.step in('voice','all'):voice(d,a.force)
    if a.step in('align','all'):align(d)
    if a.step=='list':
        for o in json.load(open(os.path.join(d,'timing.json'),encoding='utf-8'))['sentences']:print(o['i'],o['t0'],o['t1'],o['text'])
    if a.step in('check','all'):check(d,only)
    if a.step in('render','all'):render(d,only)
    if a.step in('finish','all'):finish(d)
if __name__=='__main__':main()
