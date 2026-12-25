# How to write shots.py

A shot is a Python generator. Everything before `yield` is drawn in the world and moves with the camera. Everything after `yield` is drawn on top and stays still.

```python
from film import *

@shot(0, 1, bg=N, z=(1,1.1), f=(960,500))      # covers sentences 0 and 1
def _(c, t, s):                                  # t = seconds into the shot, s(i) = when sentence i starts
    yards(c)
    player(c,'WAS',960,1045,1.4,t,'16','e','hips')
    yield
    tag(c,t,.4,1400,330,'PERSON NAME','who they are')
    if t>s(1): bigword(c,t,s(1)+.3,960,200,'THE BIG MOMENT',90,GOLD)

def thumbnail(c): ...                            # optional
finish()                                         # always the last line
```

- Canvas 1920x1080. Feet at y=1040. A person at scale 1.2 is about 640 px tall.
- **Every sentence is covered once, in order.** `finish()` stops with a message if not.
- Every function needs exactly one `yield`, even with nothing after it.
- Aim for one shot per 4-8 seconds and one idea per shot. Change something on screen every 2-3 seconds.
- Time each label to the word it goes with: `s(i)+seconds`.
- Do not give two shots the same picture back to back. Mix field action, people, places and diagrams.

## Backgrounds (`bg=`)
`N` night stadium, `NE` night empty, `D` day, `DLO` day, few fans, `DLOW` small ground, `DP` nearly empty, `DD` night, blue trim. Your own: `stadium(night,density,'hexcolor',low=False)`.
`OFF` office, `CLS` classroom, `STO` store, `BRD` pinboard, `CRT` court, `HALL` ceremony, `BR` boardroom, `PB` whiteboard, `HOME` living room, `locker(full,dark)`, `facility('day'|'dusk'|'night')`, `cell()`, `info('hexcenter','hexedge')` for diagrams, `room(wall1,wall2,floor1,floor2,extra_fn,'key')`.
Call `yards(c, offset)` on stadiums. `offset=-t*400` makes the field scroll under a runner.

## People
- `who(c,name,x,y,scale,t,pose,expr,flip=False,to=pose2,k=0..1)`: anyone in normal clothes.
- `player(c,kit,x,y,scale,t,number,skin,pose,expr,helm=True,flip=,ball=)`: facing us.
- `runner(c,kit,x,y,scale,phase,number,skin,flip=,ball=,arm=(a1,a2),still=,lean=)`: side view. `phase=t*11` runs.
- Poses: idle hips cross point shrug think wave up sad hold present. Expressions: neutral happy worried angry sly think sad shock.
- Skin: a, d light; b tan; c brown; e dark. Match the real person.
- Kits: WAS DAL NYG STL UT VA GHOST. New: `KIT['GB']=(jersey,helmet,stripe,pants,number_color,sock)`, colors from `hexc('203731')`.
- New person: `add('lombardi',skin='d',hair_col=hexc('777777'),shirt=...,jacket=...,tie=...,pants=...,glasses=True)`. Options: hair short curly slick long bun bald; mustache stubble cap(color) chubby female chibi(child) star(badge).

For football before about 1950, call `old_era()` right after the import: leather helmets, no face masks. `lcup(c,x,y,s)` is a period trophy. `import fb; fb.SHOES['NYG']=hexc('f6f2e6')` changes one team's shoe color.

## Props (before `yield`)
`football trophy ring ringbox padlock(op=0..1) calendar paper check money bar winbox star sparkle confetti picket sign bus tv bars desk table lamp couch plant window icon_man cracks egg spot(glow) dim`

## Labels (after `yield`)
- `tag(c,t,t0,x,y,'NAME','small line')`, `stamp(c,t,t0,x,y,'TEXT',tilt,size=50)`, `bigword(c,t,t0,x,y,'TEXT',size,color,tilt,t1)`, `caption(c,t,t0,t1,'text',y,size)`, `card(c,t,t0,x,y,'TITLE',['line'],w=560)`, `counter(c,t,t0,t1,x,y,from,to,'$',size)`, `scoreboard(c,x,y,'A',13,'B',7,scale)`, `bubble(...)` for sourced quotes only.
- Pop your own drawing in: `k=pop(t,t0)` then scale by `S(k)`.
- Sounds for labels are automatic. Add others with `fx(kind,t0)`: crowd chant whoosh ding tock tick thud boom heart gavel lock unlock door smash splat hit crack siren engine shutter coins paper.

## Like and subscribe shout-outs
`from shoutout import *` in `shots.py`, and call these after `yield`:
- `panel(c,t,t0,x,y,scale,'HEADING',like,sub,bell)`: big animated panel. A hand taps like, subscribe and the bell. Set `like`, `sub` and `bell` to the seconds when the narrator says the words. With no heading it shows `channel_name` from `config.json`.
- `corner(c,t,t0,t1)`: small silent button row that slides in at the bottom and leaves. Keep the area empty and use it at most once.
Give each spoken shout-out its own shot, with a character or object from that story on the left and the panel on the right (about x 1250, y 520).

`from gridiron import *` adds shared football helpers: `P`, `fans`, `crowdp`, `posts`, `field`, `plane`, `bfly`, `clockbox`, `burst`, `tally`.

## Mistakes already made once
- Tags at a head: keep them beside the face, or at least 60 px above it.
- Picket signs reach about 830 px above the feet at scale 1.15. Lower the scale if they clip.
- Text smaller than 28 px cannot be read on a phone.
- A counter must land on its number before the sentence ends.
- `scale 0` crashes the drawing. Always use `S(k)`.
- Vary the action: a video of people standing still loses viewers.

- A person who falls over is drawn from the feet, so start them near one edge and let them fall toward the middle, about 120 higher than standing.
- Sound names are only the ones in `kit/sound.py`. `check` does not test them, so a wrong name stops the video at the finish step.
- The `HALL` set has championship rings on the wall. Use it only when that fits.

## Thumbnails that get clicks
Do not reuse the small video characters for a thumbnail. Use `kit/thumb.py` (layers, `stadium`, `under` for outline and glow, `words`, `bill`, `show`). Start from `kit/example_thumb.py`, put the art in `work/<slug>/thumb_art.py` and call `thumb.show(c, thumb_art.make())` from `thumbnail(c)`.
For people other than the example, `kit/faces.py` draws close-up heads (`head`, moods angry shock sad smug firm) and shoulders (`torso`): `from faces import *`.
- One large face, chest up, filling about 40% of the frame, with a strong emotion and eyes looking at the object of the story.
- One clear conflict that reads without the title. Two to four huge words that add to the title and do not repeat it. Colour the key word.
- Blurred background, white outline and glow around the character. Keep the bottom right corner free of text (YouTube puts the video length there).
- View it at 320 pixels wide before finishing. No real logos and no realistic copy of a real face.
