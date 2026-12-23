#!/usr/bin/env python3
"""Run once:  python setup.py   Installs everything: a private .venv with the drawing and voice
packages, the font, and ffmpeg if it is missing. Then it tests drawing. Safe to run again."""
import sys,os,subprocess,shutil,platform,glob
R=os.path.dirname(os.path.abspath(__file__));os.chdir(R);W=platform.system()=='Windows';M=platform.system()=='Darwin'
if sys.version_info<(3,9):sys.exit('Python 3.9 or newer is needed.')
py=os.path.join(R,'.venv','Scripts' if W else 'bin','python'+('.exe' if W else ''))
if not os.path.exists(py):print('1/5 making .venv');subprocess.check_call([sys.executable,'-m','venv','.venv'])
print('2/5 installing the drawing and voice packages')
if subprocess.call([py,'-m','pip','install','-q','-r','requirements.txt']):
    sys.exit('Package install failed. If it mentions cairo:\n  Mac:   brew install cairo pkg-config\n  Linux: sudo apt install libcairo2-dev pkg-config python3-dev gcc\nthen run this again.')
print('3/5 installing the Poppins font')
src=[os.path.join(R,'kit','fonts',f) for f in('Poppins-Bold.ttf','Poppins-Regular.ttf')]
dst=os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\Windows\Fonts') if W else os.path.expanduser('~/Library/Fonts' if M else '~/.local/share/fonts')
os.makedirs(dst,exist_ok=True)
for f in src:
    if not os.path.exists(os.path.join(dst,os.path.basename(f))):shutil.copy(f,dst)
if W:
    import winreg
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER,r'Software\Microsoft\Windows NT\CurrentVersion\Fonts') as k:
        for f,n in zip(src,('Poppins Bold (TrueType)','Poppins (TrueType)')):winreg.SetValueEx(k,n,0,winreg.REG_SZ,os.path.join(dst,os.path.basename(f)))
elif not M and shutil.which('fc-cache'):subprocess.call(['fc-cache','-f',dst])
def have_ffmpeg():
    if W:os.environ['PATH']=os.pathsep.join([os.environ['PATH'],*glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin'))])
    return bool(shutil.which('ffmpeg') and shutil.which('ffprobe'))
print('4/5 ffmpeg')
if have_ffmpeg():print('  already installed')
else:
    for tool,cmd in(('winget',['winget','install','-e','--id','Gyan.FFmpeg','--accept-source-agreements','--accept-package-agreements']),('brew',['brew','install','ffmpeg']),('apt',['sudo','apt','install','-y','ffmpeg'])):
        if shutil.which(tool):print('  installing it with',tool,'(this can take a few minutes)',flush=True);subprocess.call(cmd);break
    else:print('  could not install it automatically. Get it from https://ffmpeg.org/download.html')
    have_ffmpeg()
print('5/5 checking')
ok=True
for t in('edge-tts',):
    if not os.path.exists(os.path.join(os.path.dirname(py),t+('.exe' if W else ''))):ok=False;print('  MISSING',t)
for t in('ffmpeg','ffprobe'):
    if not shutil.which(t):ok=False;print('  MISSING',t,'->','winget install Gyan.FFmpeg' if W else 'brew install ffmpeg' if M else 'sudo apt install ffmpeg')
r=subprocess.run([py,'-c',"import sys;sys.path.insert(0,'kit');import fb,cairo;s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s);fb.player(c,'WAS',960);fb.tag(c,1,0,960,200,'READY');print('  drawing works')"])
ok=ok and r.returncode==0
print('\nREADY. Open this folder in Claude Code and say: make a video about ...' if ok else '\nFix the lines marked MISSING, then run this again.')
