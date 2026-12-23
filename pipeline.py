#!/usr/bin/env python3
"""Script -> audio -> timing -> frames -> video, in that order, with one command.

  python pipeline.py                                  choose a video from a list
  python pipeline.py my-video                  run every step
  python pipeline.py my-video --script a.txt   start a new video from a script file
  python pipeline.py my-video --until frames   stop after a step

One name is used everywhere: scripts/my-video.txt is the script, work/my-video holds the
working files and videos/my-video holds only the finished files.

Audio is re-recorded only when the script or the voice settings change, and only changed
scenes are redrawn, so running it again is quick.
"""
import argparse, glob, hashlib, json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
STEPS = ['script', 'audio', 'timing', 'frames', 'render', 'finish']
AUDIO = ['voice.' + e for e in ('mp3', 'wav', 'm4a', 'ogg', 'flac')]


def script_path(d):
    """The script for work/<name> is scripts/<name>.txt."""
    return os.path.join(ROOT, 'scripts', os.path.basename(os.path.abspath(d)) + '.txt')


def stop(msg):
    raise SystemExit('\nSTOPPED: ' + msg)


def title(step, text):
    print(f'\n[{STEPS.index(step) + 1}/{len(STEPS)}] {step.upper()}: {text}', flush=True)


def config():
    with open(os.path.join(ROOT, 'config.json'), encoding='utf-8') as f:
        return json.load(f)


def python():
    for p in (('Scripts', 'python.exe'), ('bin', 'python')):
        p = os.path.join(ROOT, '.venv', *p)
        if os.path.exists(p):
            return p
    stop('setup has not been run. Type: python setup.py')


def studio(step, d, *extra):
    env = dict(os.environ, PYTHONUTF8='1')
    return subprocess.call([python(), os.path.join(ROOT, 'kit', 'studio.py'), step, d, *extra], cwd=ROOT, env=env) == 0


def need(ok, step):
    if not ok:
        stop(f'the {step} step failed. The reason is printed above.')


def choose():
    names = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(ROOT, 'scripts', '*.txt')))
    if not names:
        stop('no videos yet. Use --script to start one.')
    print('Which video?')
    for i, n in enumerate(names, 1):
        print(f'  {i}. {n}')
    try:
        i = int(input('Number: '))
    except (ValueError, EOFError):
        i = 0
    if not 1 <= i <= len(names):
        stop('that is not a number on the list.')
    return names[i - 1]


def record(d, force):
    """Make voice.mp3 unless the current one already matches the script and voice settings."""
    tts = config()['tts']
    with open(script_path(d), 'rb') as f:
        key = hashlib.sha256(f.read() + json.dumps(tts, sort_keys=True).encode()).hexdigest()
    stamp = os.path.join(d, 'voice.key')
    old = [os.path.join(d, a) for a in AUDIO if os.path.exists(os.path.join(d, a))]
    if old and not force:
        if not os.path.exists(stamp):
            print('Using the audio file already in the folder. Add --new-voice to replace it.')
            return
        with open(stamp) as f:
            if f.read() == key:
                print('Audio already matches the script and voice.')
                return
        print('The script or voice changed, so the audio is being recorded again.')
    # Scenes were timed to the earlier audio. Keep those times so they can follow the new voice.
    timing, plan = os.path.join(d, 'timing.json'), os.path.join(d, 'design_timing.json')
    if os.path.exists(os.path.join(d, 'shots.py')) and os.path.exists(timing) and not os.path.exists(plan):
        shutil.copy(timing, plan)
    # Set the old audio aside so a failed recording never destroys it.
    for a in old:
        os.replace(a, a + '.old')
    if not studio('voice', d, '--force'):
        for a in AUDIO:
            if os.path.exists(os.path.join(d, a)):
                os.remove(os.path.join(d, a))
        for a in old:
            os.replace(a + '.old', a)
        stop('the voice could not be recorded; any earlier audio was kept. '
             'For a 403 error, update the voice tool: pip install --upgrade edge-tts')
    for a in old:
        os.remove(a + '.old')
    with open(stamp, 'w') as f:
        f.write(key)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('dir', nargs='?', help='video name, such as my-video')
    p.add_argument('--script', help='text file to start a new video from')
    p.add_argument('--until', choices=STEPS, default='finish', help='stop after this step')
    p.add_argument('--new-voice', action='store_true', help='record the audio again')
    p.add_argument('--yes', action='store_true', help='do not pause to approve the frames')
    a = p.parse_args()
    if a.script and not a.dir:
        stop('give the new video a name too, such as my-video')
    name = os.path.basename(os.path.abspath(a.dir or choose()))
    d = os.path.join(ROOT, 'work', name)
    script = script_path(d)
    done = lambda step: STEPS.index(a.until) <= STEPS.index(step)

    # ffmpeg may be installed but missing from the PATH of a terminal opened earlier.
    if not shutil.which('ffmpeg'):
        found = glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin'))
        os.environ['PATH'] = os.pathsep.join([os.environ['PATH'], *found])
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):
        stop('ffmpeg is missing. Type: winget install Gyan.FFmpeg   then open a new terminal.')

    title('script', os.path.relpath(script, ROOT) if d.startswith(ROOT) else script)
    if a.script and os.path.abspath(a.script) != script:
        if os.path.exists(script):
            stop(f'{script} already exists. Edit that file, or choose a new name.')
        if not os.path.exists(a.script):
            stop(f'cannot find {a.script}')
        os.makedirs(os.path.dirname(script), exist_ok=True)
        shutil.copy(a.script, script)
    if not os.path.exists(script):
        stop(f'no script at {script}')
    os.makedirs(d, exist_ok=True)
    with open(script, encoding='utf-8-sig') as f:
        words = len(f.read().split())
    if not words:
        stop(f'{script} is empty.')
    print(f'{words} words, very roughly {max(1, round(words / 150))} minutes')
    if done('script'):
        return

    title('audio', config()['tts']['voice'])
    record(d, a.new_voice)
    if done('audio'):
        return

    title('timing', 'matching each sentence to the audio')
    need(studio('align', d), 'timing')
    if done('timing'):
        return

    title('frames', 'testing every scene and drawing stills')
    if not os.path.exists(os.path.join(d, 'shots.py')):
        stop('the audio and timing are ready, but the scenes are not designed yet.\n'
             f'Open Claude Code in this folder and type:  finish the {name} video\n'
             'Claude designs the scenes. Then run this again.')
    need(studio('check', d), 'frames')
    if done('frames'):
        return
    if 'stills' in config().get('approve', []) and not a.yes and sys.stdin.isatty():
        print('\nLook at the pictures in', os.path.join(d, 'check'))
        if input('Press Enter to render, or type n to stop: ').strip().lower().startswith('n'):
            return

    title('render', 'drawing the full video (the slow step)')
    need(studio('render', d), 'render')
    if done('render'):
        return

    title('finish', 'joining scenes, sound, captions and thumbnail')
    need(studio('finish', d), 'finish')
    print('\nDONE. Your files are in', os.path.join(ROOT, 'videos', name))


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        stop('cancelled. Run it again to continue where it left off.')
