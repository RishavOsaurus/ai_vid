#!/usr/bin/env python3
"""Run once:  python setup.py   Creates .venv, installs what is needed, installs the font and tests drawing."""
import sys,os,subprocess,shutil,platform
R=os.path.dirname(os.path.abspath(__file__));os.chdir(R);W=platform.system()=='Windows';M=platform.system()=='Darwin'
if sys.version_info<(3,9):sys.exit('Python 3.9 or newer is needed.')
py=os.path.join(R,'.venv','Scripts' if W else 'bin','python'+('.exe' if W else ''))
if not os.path.exists(py):print('1/4 making .venv');subprocess.check_call([sys.executable,'-m','venv','.venv'])
print('2/4 installing packages')
if subprocess.call([py,'-m','pip','install','-q','-r','requirements.txt']):
    sys.exit('Package install failed. If it mentions cairo:\n  Mac:   brew install cairo pkg-config\n  Linux: sudo apt install libcairo2-dev pkg-config python3-dev gcc\nthen run this again.')
print('3/4 installing the Poppins font')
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
print('4/4 checking')
ok=True
for t in('ffmpeg','ffprobe'):
    if not shutil.which(t):ok=False;print('  MISSING',t,'->','winget install Gyan.FFmpeg' if W else 'brew install ffmpeg' if M else 'sudo apt install ffmpeg')
r=subprocess.run([py,'-c',"import sys;sys.path.insert(0,'kit');import fb,cairo;s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s);fb.player(c,'WAS',960);fb.tag(c,1,0,960,200,'READY');print('  drawing works')"])
ok=ok and r.returncode==0
print('\nREADY. Open this folder in Claude Code and say: make a video about ...' if ok else '\nFix the lines marked MISSING, then run this again.')
