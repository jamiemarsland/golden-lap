#!/usr/bin/env python3
"""Builds video/storyboard/storyboard.html: the Golden Lap film storyboard, stills embedded. Run from the repo root."""
import base64, html, json, os, sys
SB = sys.argv[1] if len(sys.argv) > 1 else 'video/storyboard/stills'
def img(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(f'{SB}/{n}.jpg', 'rb').read()).decode()

# kind: hook | story | box | action | loop
P = [
 dict(t='0', d=22, clock=None, k='hook', title='You, to camera: the question', im='helmet-live',
  fact='CAN I BUILD A WORLD-CLASS F1 GAME IN ONE DAY?',
  screen='TO SHOOT: you to camera, as in the Golden Hour film, game footage cut in on the key words. The question goes up big in red marker, thumbnail style.',
  vo='Can I build a world-class Formula One game, in one day, using Claude? No game engine. No code. Just me, saying what looks wrong, and Claude building it. Twenty-four hours, starting now. And at the end, I\'ll give you the link, so you can race me.',
  snd='Room tone, then a beep that cues the trailer.'),
 dict(t='0:00', d=20, clock=None, k='hook', title='Hook: Lights out', im='hook1',
  screen='The coming-soon trailer, end card removed. Five lights, three beeps, launch, six cuts flat out: swoop, rain coming up the hill, tunnel, golden hour, dusk, banking. HUD in every shot.',
  vo='Nothing. Engine only.', snd='Beeps, then the engine at full volume. No music.'),
 dict(t='0:20', d=18, clock='24:00:00', k='loop', loop='open1', title='"That isn\'t footage"', im='fxoff',
  screen='Freeze on a tape frame. The filter drops away to the flat world underneath, then snaps back. A 24-hour clock appears in the corner and starts counting down.',
  vo='That isn\'t onboard footage. There\'s no car. No track. No camera. Claude typed it. I just kept saying what looked wrong. The clock\'s running.',
  snd='Engine cuts dead on "I typed it".'),
 dict(t='0:38', d=8, clock='24:00:00', k='story', title='Title card', im=None, card=True,
  screen='Over the game playing underneath, darkened, as in the Golden Hour Ride. Same banner, plus logos: This Little Thing. / How I built a pro F1 game / with my friend Claude ✳ + Spacefast ◼ / One day. No code.',
  vo='(none)', snd='Music starts here, as in the Golden Hour film.'),
 dict(t='0:46', d=40, clock='24:00:00', k='story', title='Tuesday, 17:05: this video', im='start', dec=[1], note='do you think we could make a browser based racing sim that looked like this?',
  screen='James on camera, the original YouTube Short playing on a screen beside him. He points at it as he talks: the helmet, the front tyre, the hands. Keep the Short brief and credit it on screen; it is someone else\'s footage. Then a cut to the chat with the one line typed. Caption: TUE 24 NOV · 17:05. The clock starts. TO SHOOT.',
  vo='To explain, we go back to a Tuesday evening, and this. Old Formula One onboard footage. Look where the camera is, on the driver\'s shoulder. The helmet. That front tyre. Two hands sawing at the wheel. And the picture, soft and washed out, like a tape that\'s been played too many times. So I asked Claude one question: could we make a racing game in a browser that looks like this? Not in a game engine. One web page. And from then on, we had a deal. I\'m the art director. Claude is the coder. I never write a line. My job is taste: look at it, and say what\'s wrong. Its job is to build it. Then we test it, and go again.',
  snd='Music under; engine bed low.'),
 dict(t='1:16', d=35, clock='23:40:00', k='box', box='01', title='Underneath, it\'s wire', note="We still don't have that film quality that's in the video. How do we get that?", im='wire', dec=[2],
  screen='One continuous shot at speed (raw/tricks/layers.mp4). The whole world in cream wireframe on black: the car, every tree, the road. Then it colours in: flat, plastic, toy-like. Then the tape goes on and it becomes footage. Callouts on the tape: 432 lines. 32% of each frame bleeds into the next. Caption at 17:25: TWENTY MINUTES IN.',
  vo='Underneath, the whole world looks like this. Wire. Colour it in, and it looks like this, which is, frankly, rubbish. Then Claude said something that surprised me. Most of that old onboard look isn\'t the car, or the track. It\'s the camera, and the tape. So it ran the picture through a filter. Bend the lens. Smear the colour. Let a third of every frame bleed into the next. And twenty minutes in, the same toy world turned into footage.',
  snd='Engine low under the wire, full the moment the tape goes on.'),
 dict(t='1:46', d=8, clock=None, k='action', title='Action break: the tunnel', im='tunnel',
  screen='Eight seconds flat out through the tunnel. No words, no graphics except the HUD.', vo='(none)', snd='Engine at full volume, tunnel echo.'),
 dict(t='0', d=24, clock=None, k='box', box='02', title='Why is it so watchable?', im='goldenlines', dec=[3],
  fact='HORIZON ON THE GOLDEN LINE · VANISHING POINT ON THE GOLDEN POINT',
  screen='Freeze on the tunnel frame. Draw the golden lines on, one at a time: the horizon sits on the top line; the tunnel disappears on the top-right crossing. Hold.',
  vo='So why is it so watchable? I assumed some clever maths. The golden ratio, maybe. It isn\'t. The whole camera is five numbers, tuned by eye. And yet, look. The horizon sits on the golden line. And the tunnel disappears right on the golden point. Nobody planned that. So what is going on?',
  snd='Engine drops away under the freeze.'),
 dict(t='0', d=24, clock=None, k='box', box='02', title='Trick one: a low eye', im='height',
  fact='HOW FAST THE ROAD LOOKS = SPEED ÷ EYE HEIGHT',
  screen='The height side-by-side (raw/camera/cmp-height): eye at 0.95 m against 1.70 m, same lap, same speed. Draw a simple diagram of two eyes above the road, the low one with the road rushing under it.',
  vo='Trick one. The camera is low. Ninety-five centimetres, about where your head is in a single-seater. How fast the road seems to rush at you depends on your speed, divided by how high your eyes are. Same speed, lift the camera to head height, and look. The helmet\'s gone, and so is the speed. It\'s a TV camera now.',
  snd='Both sides play with engine sound.'),
 dict(t='0', d=24, clock=None, k='box', box='02', title='Trick two: a very wide lens', im='tunnel',
  fact='92° TALL = ABOUT 120° WIDE · GOPRO WIDE',
  screen='The lens side-by-side in the tunnel (raw/camera/cmp-lens): 92° against 60°. Arrows on the walls and lights as they stretch and accelerate towards the edges of the frame.',
  vo='Trick two. The lens is very wide. About a hundred and twenty degrees across, like a GoPro. A wide lens stretches the edges of the picture, so the walls and the lights speed up as they reach the sides. And the edges of your eyes are what feel speed. Narrow it to sixty, and the tunnel goes calm.',
  snd='Tunnel echo on both.'),
 dict(t='0', d=22, clock=None, k='box', box='02', title='Trick three: blur that grows with speed', im='height',
  fact='BLUR GENTLE IN TOWN · HEAVY FLAT OUT',
  screen='The blur side-by-side (raw/camera/cmp-blur): blur on against off at 280 km/h. Then a graphic of streaks radiating from the vanishing point, getting longer as the speedo climbs.',
  vo='Trick three. The blur streaks out from the point you\'re heading for, and it grows with speed. Gentle in town, heavy flat out. Add the shake from the road and the kerbs, and the tape smearing. Turn the blur off, and it\'s a video game again.',
  snd='Engine at full volume.'),
 dict(t='0', d=22, clock=None, k='box', box='02', title='Trick four: the things that never move', im='tunnel',
  fact='STILL TYRE + STILL HELMET + WORLD RUSHING PAST = SPEED',
  screen='The locked view (raw/camera/locked): circle the tyre, the mirror and the helmet; they never move. Then the tunnel lights ticking past, counted on screen like a metronome.',
  vo='Trick four. The tyre, the mirror and the helmet never move in the frame, while everything behind them rushes past. Your brain reads speed from that contrast. And the tunnel lights flick past like a metronome, which tells you exactly how fast you\'re going. None of it was a formula. Claude copied the spot where teams in the nineties bolted their cameras, the one place on a car where speed looks terrifying.',
  snd='Tunnel lights ticking, in time with the engine.'),
 dict(t='2:39', d=22, clock='23:32:00', k='story', title='Looking: not quite', note='The helmet is perfect :)', im='nosebefore',
  screen='Rapid "before" stills, each struck out in red marker: wheel hovering in the barrier, a black slab for a shadow, no tyre marks. Then the helmet, circled: PERFECT. DO NOT TOUCH.',
  vo='Then I started looking. That\'s the whole job, really. You look, and say what\'s wrong. The wheel hovered in the barrier. The shadow was a black slab. One thing at a time, it fixed them. The one thing I never asked it to change, was the helmet.',
  snd='Music, engine low.'),
 dict(t='3:01', d=30, clock='23:25:00', k='box', box='03', title='Sixty dots make a circuit', note='can we take the best bits from the best grand prixs, e.g. the swooping bit at Spa, the Monza fast corner, the tunnel and Monte Carlo?', im='aerialwire', dec=[4],
  screen='The climb (raw/tricks/climb-wire.mp4, climb-tape.mp4): from the cockpit, straight up, until the whole lap lies below like a model. Then the sixty control points light up one by one, the curve threads through them, and each famous corner flashes its caption.',
  vo='Here\'s the whole thing from above. The idea was mine: the best bits of the best circuits, in one lap. Claude made it from sixty dots. It placed them, a swoop like Spa, a long right like Monza, the tunnel from Monaco, then drew one smooth curve through every dot, and chopped it into slices every three metres. One thousand, three hundred and forty-five slices. Six metres of tarmac each side, a kerb wherever the curve gets tight. Four kilometres of road, from sixty dots.',
  snd='Wind as the camera climbs; the engine falls away below.'),
 dict(t='3:31', d=28, clock='23:24:00', k='box', box='04', title='The box of tricks', im='flat',
  screen='Quick-fire, all filmed (video/raw/tricks): one tree turning, wire then lit (tree-ball), then the forest filling in around the car (forest-grows). The car flying apart into its 113 pieces, solid and wire (car-apart, car-apart-wire). The 21 textures laid out as a sheet: the window, the helmet stripes, the dials, the crowd (textures-sheet). The upside-down view from under the road (puddle-camera, puddle-compare).',
  vo='And it\'s all tricks. Every tree is the same lumpy ball, wobbled with a sine wave, and copied three thousand three hundred times. One in ten is tinted purple, because the trees in the old footage are. Behind them, the forest is one flat green wall. The city is one painted window, repeated. The crowd in the grandstand is coloured confetti. The car is a hundred and thirteen boxes and tubes. Not one photograph. Twenty-one textures, all painted in code. And the puddles? A second camera, upside down, under the road.',
  snd='A tick on each trick; engine up between.'),
 dict(t='3:26', d=20, clock='23:20:00', k='story', title='Online in 34 minutes', note='I want there to be a leaderboard. The lap time should be about 1 min. It will be a 1 lap challenge, maybe call it the golden lap.', im='hud', dec=[5],
  screen='Caption 17:39: LIVE. The public address appears. First lap posted: 1:44.066 · JAMIE M. The computer\'s lap beside it: 1:10.8.',
  vo='My next note: one lap, about a minute, a leaderboard, and call it the Golden Lap. Thirty-four minutes in, it was online, with a leaderboard for the whole world, published by Spacefast. So I had a go. One minute forty-four. The computer, which never misses a braking point, did one minute ten.',
  snd='A flat little thud on 1:44.'),
 dict(t='3:46', d=30, clock='22:20:00', k='box', box='05', title='The sound is the speed', note='the sound is incredibly important', im='dusk', dec=[6],
  screen='Engine to full volume; the shouted lines slammed up on screen. Then the four loops drawn as pitch lines (125, 154, 250, 285 Hz) cross-fading as the revs climb.',
  vo='(shouted) That engine isn\'t a real car! I described it in words! And ElevenLabs made it! (engine cuts) Sorry. Claude can\'t hear, so it measured the pitch of every loop, kept the four that held steady, and threw the rest away.',
  snd='Engine up 6 dB, then dead silence.'),
 dict(t='0', d=34, clock='18:00:00', k='story', title='Rain, by taste', im='swooprain', dec=[10],
  note="the rain is bad. check out how we did weather on our zwift golden hour ride, that rain was perfect",
  notes=["the rain is bad", "those puddles arent very good tbh", "honestly they dont look like puddles, there's no reflection at all?", "still too many puddles", "when its raining and im in the tunnel it looks like its not raining"],
  screen='A chain of note cards, each struck through as the fix lands, each over its before and after: flat rain lines, then rain borrowed from the cycling game; flat puddles, then the upside-down camera (raw/tricks/puddle-compare); too many puddles, then half as many; dry the moment you leave the tunnel, then rain that keeps falling outside it.',
  vo='Then weather. My first note on the rain: it\'s bad. Look at how we did it in my cycling game. So Claude went and read it, and borrowed it. Then puddles. Not very good. Honestly, they don\'t look like puddles, there\'s no reflection. So it put a second camera upside down under the road. Still too many puddles. Half as many. And in the tunnel, it looked like it had stopped raining outside. Fixed. Five notes, five builds, five tests. None of that is code. It\'s taste.',
  snd='Rain bed; a pencil scratch as each note is struck through.'),
 dict(t='0', d=26, clock='15:00:00', k='story', title='A different sky every day', im='start-forecast', dec=[13],
  note="i wonder if the leaderboard should start anew every day? ... or maybe an all time leaderboard, and a daily leaderboard?",
  notes=["might be nice to show the actual date and the forecast?", "we dont need to say dusk, just the weather", "golden should say sunny"],
  screen='The start screen with its seven-day forecast (stills/start-forecast). Then the finish panel: the forecast on top, today\'s board underneath (stills/finish-board). The weather grid cycles behind: sunny, rain, fog, clear, rainy dusk.',
  vo='Then I wondered, should the leaderboard start again every day? So now there\'s today\'s lap. The same circuit, under a different sky every day, the same for everyone in the world, with its own board. And because the weather is worked out from the date, the game knows what\'s coming. So I asked for a forecast, like the telly. Then I trimmed it, because it said dusk. Nobody says dusk. Just the weather.',
  snd='Music lifts; engine low.'),
 dict(t='0', d=24, clock='12:00:00', k='loop', loop='open2', beat='But', title='But nobody can drive it', im='hud', dec=[7],
  screen='The clock flashes red: SAT 13:00, 19 hours left. Over a twitchy keyboard lap: the first time on the board, 1:44.066. Four attempts at the steering, struck out one by one in red marker.',
  vo='It looks incredible. It sounds incredible. But nobody can drive it. On a keyboard the car twitches like it\'s scared of the road. Four goes at fixing the steering, and it still feels wrong. A racing game you can\'t drive is a screensaver. My notes had made it beautiful. They couldn\'t make it drivable.',
  snd='Music drops to a ticking pulse that stays until loop 2 closes.'),
 dict(t='0', d=25, clock='10:40:00', k='box', box='06', beat='So', title='So I raced with my bare hands', note="I've seen some music apps where folks control sound by their hands, I kinda feel like something like this would be amazing, so I didn't have to click little keys on my keyboard", im='helmet-live', dec=[8],
  screen='The camera view: knuckles found, a yellow line between them, its tilt becoming the wheel angle. Fists close: the brake lamp lights. The player dressed as the driver, in the helmet. Clock ticking in the corner.',
  vo='So, with half the day left, I gambled on a slightly silly idea of mine. What if I just held my hands up, like a wheel? The camera finds my two hands. The tilt of the line between them is the steering. Squeeze, and it brakes. And because it can see me, it puts me in the helmet. If this didn\'t work, I\'d just thrown away hours I didn\'t have.',
  snd='Ticking under; engine revving on the grid with the hands.'),
 dict(t='0', d=16, clock='08:20:00', k='action', beat='And', title='And it drives', im='golden',
  screen='Full speed, fast cuts. The lap times fall in the corner: 1:44 on the keyboard, 1:06, then 1:00.340 with hands. The ticking fades, but does not stop.',
  vo='And it worked. One minute forty-four on the keyboard. One minute, point three four, with my hands. It was so clever. For about an hour.',
  snd='Ticking fades low; engine and music up.'),
 dict(t='0', d=12, clock='05:00:00', k='loop', loop='open3', beat='But', title='But then it breaks', im='grid',
  screen='The clock goes red: SAT 23:10, 9 hours left. Mid-lap the wheel goes level, the label reads COASTING, the car runs on without the driver and slides off into the barrier.',
  vo='But then the steering started dying. Every few laps, the car just carried on without me.',
  snd='Engine, then a dull thud. Silence.'),
 dict(t='0', d=28, clock='04:20:00', k='box', box='07', loop='close3', beat='So', title='So Claude built a black box', im='diagnostics',
  screen='The real diagnostics panel. 45 identical errors in three bursts. Zoom on the line: Cannot read properties of undefined (reading \'x\'). Draw the hand with no fingers. The fix lands; the ticking comes back.',
  vo='Claude guessed my laptop overheating. Wrong. Then my arms getting tired. Also wrong. It has no camera and no hands, so it couldn\'t see the problem. So it built a black box, a panel that records everything. One screenshot later, there it was. Every couple of minutes, the tracker handed back a hand with no fingers.',
  snd='Ticking returns.'),
 dict(t='0', d=26, clock='03:00:00', k='story', beat='But', title='But then my brother tried it', noteby="My brother's notes", note='too abrupt. too sensitive. could you squeeze fists to brake, like you would naturally?', im='helmet-live', dec=[8, 9],
  screen='TO SHOOT: your brother at the laptop, hands up, the car in the wall again and again. If there is no footage, you on camera telling it, cut against the camera view and the car sliding off. His three notes slammed up in red marker: TOO ABRUPT. TOO SENSITIVE. "CAN I SQUEEZE TO BRAKE?"',
  vo='So I got my brother to beta test it. And it was horrible to watch. Too sensitive. Too abrupt. The car in the wall, again, and again. Clever? Yes. Usable? No. He did have one good idea though. Squeeze your fists to brake, like you would on a real wheel. So we built that, calmed the steering right down, and added a Beginner mode where the car sorts out its own speed. Better. But still not something you\'d hand to your mum.',
  snd='Engine stuttering and crashing; ticking loud.'),
 dict(t='0', d=24, clock='01:40:00', k='loop', loop='close2', beat='So', title='So your phone is the wheel', note='im playing through my projector, and my laptop is not close to me. can i play again without walking to the laptop?', im='start', dec=[11],
  screen='TO SHOOT: scan the code on screen, the phone becomes a wheel, the car turns on the big screen behind as the phone tilts. Then a wide shot: someone driving on the projector from across the room, phone in hand.',
  vo='So we tried the thing everyone already has in their pocket. Scan a code, and your phone becomes the steering wheel. Tilt it to steer. Touch the screen to brake. And when the lap is done, tap GO AGAIN from across the room. The hands are still in there, for show-offs like me. But the phone is how everyone else drives it.',
  snd='Ticking stops dead on the first tilt.'),
 dict(t='0', d=26, clock='00:50:00', k='action', beat='And', title='And the last fifty minutes: final notes', im='golden', dec=[12],
  notes=["those smudges are great, lets add to the game", "we kinda need a finish line - could you mock one up", "the watch reply is kinda crappy ... i want the graphics to be like the game ideally", "we cant really read it, so im minded to remove it"],
  screen='The clock runs on from SUN 07:00, red, the time left ticking under it. Three last note cards over full-speed footage, each answered: lens smudges in the game; the front tyre pinned to the road at Eau Rouge (before and after); the Spacefast banner going by as a blur, then gone.',
  vo='Fifty minutes left, and the notes kept coming. Those smudges on the lens in the trailer? Put them in the game. At Eau Rouge, the front tyre looks like it\'s floating. Pin it to the road. And a sponsor banner, which I cut, because at two hundred and eighty, nobody can read it.',
  snd='Engine and music together, the loudest moment, with the ticking on top.'),
 dict(t='0', d=24, clock='00:00:00', k='loop', loop='close1', title='The clock runs out', im='raintun',
  screen='The clock hits SUN 08:00, TIME\'S UP, and freezes. Over action, ticked off: one day of work · online · world leaderboard · steer with your phone, or your hands · rain · challenge a friend. Small caption: 24 hours of work, over a few evenings.',
  vo='One day of work. A Formula One game that looks like old tape, that you drive with your phone, or your bare hands, online, with a leaderboard for the whole world. Is it pro? I\'ll let you judge that.',
  snd='Music resolves; a beat of silence after "judge that".'),
 dict(t='0', d=25, clock=None, k='hook', title='Payoff: back to the tape', im='endcard',
  screen='Over the last of the playing footage: your daughters\' times on the board beside yours. Then the end card from the trailer, with the Claude and Spacefast logos and the address.',
  vo='None of it needed me to write code. My job was taste. Claude\'s was code. It needed an eye, the patience to keep saying not quite, and a brother willing to crash a lot. The link\'s below. My time\'s on the board. Come and beat it.',
  snd='Engine fades into the distance.'),
]
DEC = [
 (1, 'TUE 17:10', 'Claude', 'One web page, not a game engine', 'Three.js in a single file. No downloads, no build step; anyone can open the link and play.'),
 (2, 'TUE 17:06', 'Claude', 'The look is the camera and the tape, not the graphics', '"About 70% of the look is one shader." Low-poly trees stop mattering once the tape is on.'),
 (3, 'TUE 17:20', 'Both', 'Tune the camera by eye against the reference', 'James sent four more reference frames; Claude lowered and levelled the camera, 80° to 92° lens, axle 0.5 m closer.'),
 (4, 'TUE 17:30', 'James', 'An original lap built from the best corners', 'The best bits of the best grands prix: Spa\'s swoop, Monza\'s long right, Monaco\'s tunnel. Copies no real track.'),
 (5, 'TUE 17:30', 'James', 'One lap, about a minute, a world leaderboard: the Golden Lap', 'A minute means one more go. A board turns a demo into a game. Online 34 minutes in.'),
 (6, 'TUE 17:20', 'James', 'Sound matters as much as the picture', '"The sound is incredibly important." A described engine from ElevenLabs, chosen over the synth.'),
 (7, 'WED 06:02', 'James', 'Steer with your hands', 'From music apps you play with your hands. Real analogue steering from a webcam.'),
 (8, 'THU', 'Tester', 'Squeeze to brake, full throttle at rest', 'From my brother\'s beta test, which was horrible to watch. How you would grip a real wheel.'),
 (9, 'THU', 'James', 'Beginner and Pro', 'The car picks the speed in Beginner, so a newcomer only steers.'),
 (10, 'THU', 'James', 'Copy what already worked', '"Check out how we did it on the golden hour ride." Rain and the road surface came from the cycling game.'),
 (11, 'THU', 'James', 'The phone becomes the main wheel', 'Hands were clever but hard for anyone else. Everyone has a phone, and it works from across the room.'),
 (12, 'SAT', 'James', 'Cut what can\'t be read at speed', 'The Spacefast banner: lovely in a still, a blur at 280 km/h.'),
 (13, 'THU', 'James', 'A different sky every day, with a forecast', 'Today\'s lap and its own board; a seven-day forecast that says the weather only.'),
 (14, 'WED 15:10', 'James', 'Ask for a paper with mockups, then choose', 'Two papers: nine ideas with a build order, then the start screen. Claude drafts the options; James picks. Most of the game came from the first one.'),
]
# ---- the weekend: a real clock, Saturday 08:00 to Sunday 08:00, and the times James says out loud ----
def _find(t):
    for i, p in enumerate(P):
        if p['title'] == t: return i
    raise KeyError(t)
RETITLE = {'Tuesday, 17:05: this video': '8am: this video', 'Online in 34 minutes': 'Online, with a leaderboard', 'And the last fifty minutes: final notes': 'And the last hours: final notes'}
for a, b in RETITLE.items(): P[_find(a)]['title'] = b
# the brother's test comes on Saturday night, before the late-night breakdown
_b = P.pop(_find('But then my brother tried it')); P.insert(_find('But then it breaks'), _b)
# ---- three parts, after the science of the shot ----
ACTS = [('Part one: art direction', 'ART DIRECTION', 'THE LOOK · THE TRACK · THE CAR · THE SOUND', 'Part one. Art direction. My job. Making it look and sound like that footage.', 'wire'),
        ('Part two: game mechanics', 'GAME MECHANICS', 'STEERING · BRAKING · THE PHONE', 'Part two. Making it drivable. This is where it all went wrong.', 'grid'),
        ('Part three: community', 'COMMUNITY', 'LEADERBOARDS · WEATHER · A DIFFERENT SKY EVERY DAY', 'Part three. Making it something people come back to.', 'start-forecast')]
for i, (t, name, sub, vo, im) in enumerate(ACTS):
    P.append(dict(t='0', d=7, clock=None, k='story', title=t, im=im, act=['PART ONE', 'PART TWO', 'PART THREE'][i], actname=name, actsub=sub,
                  screen=f'Part card over the game, darkened: {["PART ONE", "PART TWO", "PART THREE"][i]} · {name}, and under it {sub}. Every step in this part runs problem, failure, fix.', vo=vo, snd='A single low beep, like the start lights.'))
P.append(dict(t='0', d=34, clock=None, k='box', box='3D', title='One web page: how three.js works', im='wire',
  fact='SCENE + CAMERA + MESHES + RENDERER · 60 TIMES A SECOND',
  screen='TO MAKE: the four building blocks of three.js, drawn one at a time over the wire world: a SCENE (an empty box), a CAMERA (the onboard camera, its view cone), a MESH (the one tree: its wire shape is the GEOMETRY, then it gets its MATERIAL, raw/tricks/tree-ball), and the RENDERER (frames ticking at 60 a second). Then the car flying apart into its meshes (raw/tricks/car-apart-wire). TO SHOOT: index.html scrolling in an editor, with the single script line at the top circled in red: three.js r128, one line.',
  vo='So how do you build a world inside a web page? Claude used three.js, the most popular way to draw 3D in a browser. It\'s one line at the top of one file. And then everything is just four things. A scene, which is an empty world. A camera, which is where you look from. Meshes: every object is a shape, called a geometry, wearing a material, which is its paint. And a renderer, which draws what the camera sees, sixty times a second. That\'s it. The trees, the track, the car. Shapes and paint. This game draws two scenes every frame, the world, and the cockpit on top, then runs the whole picture through the tape. The entire game is one file. Two thousand, two hundred lines.',
  snd='A soft tick on each building block; engine low.'))
P.append(dict(t='0', d=30, clock=None, k='action', title='Playing it', im='golden',
  screen='TO SHOOT: you, shot from the side at the projector, phone in hand as the wheel, cut against the actual gameplay on screen (the same lap, recorded). Then your daughters, same camera angle and framing, one after the other, cut against their laps. Let their reactions run: the launch, the swoop, a crash, a laugh. Their times go up on the board at the end.',
  vo='(none)', snd='Engine at full volume, the room\'s real sound under it: laughing, shouting, the phone buzzing.'))
P.append(dict(t='0', d=34, clock=None, k='story', title='So I asked for a paper, with mockups', im='paper-next-steps-top', dec=[14],
  note='what else could we do to improve the game? could you write a paper with mockups?',
  notes=['love it, lets go', 'i want 99% of folks to use their phone... could you write a paper, with mockups, of how we redesign this start screen'],
  screen='The real papers, scrolling (raw/papers): "What would make Golden Lap better", nine ideas with mockups drawn in the game\'s colours and a build order. Each mockup dissolves into the feature as it was built: the ghost, the daily lap, challenge links, the phone wheel. Then the second paper, "A start screen that says pick up your phone", dissolving into today\'s scan screen.',
  vo='And when I ran out of ideas, I did what I\'d do with a design team. I asked for a paper. What else could we do? Write it up, with mockups. Ten minutes later: nine ideas, every one drawn in the game\'s colours, and an order to build them in. A ghost of your best lap. A lap that changes every day. Challenge links, to send to a friend. Your phone as the wheel. I read it, said love it, let\'s go, and it built them, one by one. Later, a second paper: redesign the start screen, so everyone picks up their phone. That\'s the collaboration. I don\'t write code. I ask for options, and I choose.',
  snd='Page turns; engine low under it.'))
# ---- the camera tricks as one-shot demonstrations: same car, same speed, one setting slides, then snaps back ----
_t = P[_find('Trick one: a low eye')]
_t.update(gauge=['CAMERA HEIGHT', 0.95, 1.70, ' M', 2], im='height',
  screen='One continuous shot, full screen (raw/camera/morph-height): our view at speed; from 3 s the camera rises to head height, 1.70 m, as the car keeps going; it holds; then it drops back to 0.95 m. A gauge on screen shows the height moving, with SAME CAR · SAME SPEED pinned under it. After it, the side-by-side as a two-second recap.',
  vo='Trick one. The camera is low. Same car, same speed. Now watch, as I lift the camera to head height in a normal car. The speed just drains away. How fast the road seems to rush at you depends on your speed, divided by how high your eyes are. Drop it back to ninety-five centimetres, single-seater height, and it\'s terrifying again.')
_t = P[_find('Trick two: a very wide lens')]
_t.update(gauge=['LENS', 92, 60, '°', 0],
  screen='One continuous shot in the tunnel (raw/camera/morph-lens): our 92° lens; from 3 s it narrows to 60°, what most games use; it holds; then it snaps back. Gauge shows the lens angle, SAME CAR · SAME SPEED pinned. Then the side-by-side as a recap.',
  vo='Trick two. The lens. Same car, same speed, through the tunnel. Now I narrow it, to what most games use. The walls calm right down. A wide lens stretches the edges of the picture, and the edges of your eyes are what feel speed. Ours is about a hundred and twenty degrees across. Like a GoPro.')
_t = P[_find('Trick three: blur that grows with speed')]
_t.update(gauge=['MOTION BLUR', 100, 0, '%', 0],
  screen='One continuous shot at speed (raw/camera/morph-blur): our blur; from 3 s it fades out to nothing; it holds; then it comes back. Gauge shows the blur, SAME CAR · SAME SPEED pinned. Then the side-by-side as a recap.',
  vo='Trick three. The blur. Same car, same speed. Now I take the blur away, and it\'s a video game again. Ours streaks out from the point you\'re heading for, and it grows with speed. Gentle in town. Heavy, flat out. Bring it back, and you\'re in the car.')
ORDER = ['You, to camera: the question', 'Hook: Lights out', '"That isn\'t footage"', 'Title card',
 '8am: this video', 'Why is it so watchable?', 'Trick one: a low eye', 'Trick two: a very wide lens', 'Trick three: blur that grows with speed', 'Trick four: the things that never move',
 'Part one: art direction', 'One web page: how three.js works', "Underneath, it's wire", 'Action break: the tunnel', 'Looking: not quite', 'Sixty dots make a circuit', 'The box of tricks', 'The sound is the speed',
 'Part two: game mechanics', 'But nobody can drive it', 'So I raced with my bare hands', 'And it drives', 'But then my brother tried it', 'But then it breaks', 'So Claude built a black box', 'So your phone is the wheel',
 'Part three: community', 'Online, with a leaderboard', 'So I asked for a paper, with mockups', 'Rain, by taste', 'A different sky every day',
 'And the last hours: final notes', 'The clock runs out', 'Playing it', 'Payoff: back to the tape']
assert sorted(ORDER) == sorted(p['title'] for p in P), set(ORDER) ^ set(p['title'] for p in P)
P.sort(key=lambda p: ORDER.index(p['title']))
# ---- the opening: James to camera, then the trailer with no words, then the title, then the film ----
_o = P[_find('You, to camera: the question')]
_o.update(title='You, to camera: the challenge', loop='open1', fact='CAN I BUILD A WORLD-CLASS F1 GAME IN ONE DAY?',
  screen='TO SHOOT: just you, to camera, as in the Golden Hour film. No game footage until the last line. On "it\'s incredible" you point at the screen, and it cuts straight to the trailer.',
  vo='This weekend, I set myself a challenge. Can I build a world-class Formula One game, in one day, using Claude? No code. No game engine. I\'m the art director. Claude is the coder. Eight o\'clock Saturday morning, the clock starts. Stay to the end and you can race it yourself. And honestly? It\'s incredible.',
  snd='Room tone only. Hard cut to the trailer\'s first beep on the point.')
P.pop(_find('"That isn\'t footage"'))
P[_find('Hook: Lights out')].update(screen='The coming-soon trailer, end card removed, straight off your point. No voiceover. Five lights, three beeps, launch, six cuts flat out.', vo='(none)')
ORDER.remove('"That isn\'t footage"'); ORDER[0] = 'You, to camera: the challenge'
P.sort(key=lambda p: ORDER.index(p['title']))
CLOCK = {'8am: this video': 'SAT 08:00',
 'Why is it so watchable?': 'SAT 08:05', 'Trick one: a low eye': 'SAT 08:10', 'Trick two: a very wide lens': 'SAT 08:15', 'Trick three: blur that grows with speed': 'SAT 08:20', 'Trick four: the things that never move': 'SAT 08:25',
 'Part one: art direction': 'SAT 08:33', 'One web page: how three.js works': 'SAT 08:35', "Underneath, it's wire": 'SAT 08:40', 'Action break: the tunnel': 'SAT 08:50', 'Looking: not quite': 'SAT 09:10', 'Sixty dots make a circuit': 'SAT 09:30',
 'The box of tricks': 'SAT 10:00', 'The sound is the speed': 'SAT 11:30',
 'Part two: game mechanics': 'SAT 12:55', 'But nobody can drive it': 'SAT 13:00', 'So I raced with my bare hands': 'SAT 14:00', 'And it drives': 'SAT 17:45', 'But then my brother tried it': 'SAT 19:30',
 'But then it breaks': 'SAT 23:10', 'So Claude built a black box': 'SUN 00:30', 'So your phone is the wheel': 'SUN 03:00',
 'Part three: community': 'SUN 03:55', 'Online, with a leaderboard': 'SUN 04:00', 'So I asked for a paper, with mockups': 'SUN 04:30', 'Rain, by taste': 'SUN 05:00', 'A different sky every day': 'SUN 06:00',
 'And the last hours: final notes': 'SUN 07:00', 'The clock runs out': 'SUN 08:00', 'Playing it': None, 'Payoff: back to the tape': None}
for p in P: p['clock'] = CLOCK.get(p['title'])
SAY = {   # the time, and what's at stake, said out loud at the start of every step
 '8am: this video': 'Eight o\'clock, Saturday morning. Twenty-four hours.',
 'One web page: how three.js works': 'Eight thirty-five.',
 "Underneath, it's wire": 'Twenty to nine. Twenty-three hours left, and all I have is a toy.',
 'Looking: not quite': 'Ten past nine. It looks like footage. But it doesn\'t look right.',
 'Sixty dots make a circuit': 'Half nine, and there\'s still no track.',
 'The box of tricks': 'Ten o\'clock. Twenty-two hours left.',
 'The sound is the speed': 'Half eleven. It looks right, but it sounds thin.',
 'But nobody can drive it': 'One o\'clock. Nineteen hours left.',
 'So I raced with my bare hands': 'Two o\'clock.',
 'And it drives': 'Quarter to six. Fourteen hours left.',
 'But then my brother tried it': 'Half seven. Twelve and a half hours left.',
 'But then it breaks': 'Ten past eleven at night. Nine hours left.',
 'So Claude built a black box': 'Half past midnight, and I can\'t see what\'s wrong.',
 'So your phone is the wheel': 'Three a.m. Five hours left.',
 'Online, with a leaderboard': 'Four a.m. It drives. But a racing game with nobody to race is lonely.',
 'So I asked for a paper, with mockups': 'Half four. Three and a half hours left, and I\'m out of ideas.',
 'Rain, by taste': 'Five a.m. Three hours left, and it\'s always sunny.',
 'A different sky every day': 'Six o\'clock. Two hours left.',
 'And the last hours: final notes': 'Seven o\'clock. One hour left.',
 'The clock runs out': 'Eight o\'clock, Sunday morning. Time\'s up.'}
for p in P:
    if SAY.get(p['title']) and p['vo'] != '(none)': p['vo'] = SAY[p['title']] + ' ' + p['vo']
def _vo(t, a, b):
    p = P[_find(t)]; assert a in p['vo'], (t, a); p['vo'] = p['vo'].replace(a, b)
_vo('8am: this video', 'To explain, we go back to a Tuesday evening, and this.', 'It started with this.')
P[_find('Online, with a leaderboard')]['vo'] = SAY['Online, with a leaderboard'] + ' My note, from the very first hour: one lap, about a minute, a leaderboard for the whole world, and call it the Golden Lap. So that\'s what it became. Published by Spacefast, with one board for everyone, and a ghost of your best lap to chase.'
_vo('And the last hours: final notes', 'Fifty minutes left, and the notes kept coming.', 'And the notes kept coming.')
_vo('So I raced with my bare hands', 'So, with half the day left, I gambled', 'So I gambled')
_vo('The clock runs out', 'One day of work.', 'Twenty-four hours.')
P[_find('So your phone is the wheel')]['beat'] = 'So'
# milestones: the game so far, from idea to finished
MILE = ['LOOK', 'TRACK', 'SOUND', 'DRIVABLE', 'PHONE', 'ONLINE', 'WEATHER', 'DAILY', 'FINISHED']
for t, m in {"Underneath, it's wire": 'LOOK', 'Sixty dots make a circuit': 'TRACK', 'Online, with a leaderboard': 'ONLINE', 'The sound is the speed': 'SOUND',
             'Rain, by taste': 'WEATHER', 'A different sky every day': 'DAILY', 'And it drives': 'DRIVABLE', 'So your phone is the wheel': 'PHONE', 'The clock runs out': 'FINISHED'}.items():
    P[_find(t)]['mile'] = m
_t = 0
for p in P: p['t'] = f'{_t // 60}:{_t % 60:02d}'; _t += p['d']
KIND = {'hook': 'Hook', 'story': 'Story', 'box': 'Inside the black box', 'action': 'Action', 'loop': 'Loop'}
LOOP = {'open1': 'Opens loop 1', 'close1': 'Closes loop 1', 'open2': 'Opens loop 2', 'close2': 'Closes loop 2', 'open3': 'Opens loop 3', 'close3': 'Closes loop 3'}
def secs(t): m, s = t.split(':'); return int(m) * 60 + int(s)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'final.py')).read())      # the rewritten script, 29 Nov
_t = 0
for p in P: p['t'] = f'{_t // 60}:{_t % 60:02d}'; _t += p['d']
LI = {p['loop']: i for i, p in enumerate(P) if p.get('loop')}
TOTAL = secs(P[-1]['t']) + P[-1]['d']
e = html.escape
def notecard(p):
    ns = ([p['note']] if p.get('note') else []) + [x for x in p.get('notes', []) if x != p.get('note')]
    return ('<div class="notes"><span class="nl">' + e(p.get('noteby', "James's note" if len(ns) == 1 else "James's notes")) + '</span>' + ''.join(f'<q>{e(x)}</q>' for x in ns) + '</div>') if ns else ''
cards = []
for i, p in enumerate(P):
    pic = f'<img src="{img(p["im"])}" alt="" loading="lazy">' if p['im'] else ('<div class="tcard"><div class="tl">This Little Thing.</div><div class="th">How I built a pro F1 game</div><div class="tw">with my friend <b>Claude</b> <span class="lg c">✳</span> + <b>Spacefast</b> <span class="lg s"></span></div><div class="tn">One day. No code.</div></div>')
    chips = f'<span class="chip k-{p["k"]}">{KIND[p["k"]]}{" · " + p["box"] if p.get("box") else ""}</span>'
    if p.get('loop'): chips += f'<span class="chip lp">{LOOP[p["loop"]]}</span>'
    if p.get('mile'): chips += f'<span class="chip ml">Milestone · {p["mile"]}</span>'
    if p.get('dec'): chips += ''.join(f'<a class="chip dc" href="#d{n}">Decision {n}</a>' for n in p['dec'])
    clock = f'<span class="clk">{p["clock"]}</span>' if p.get('clock') else (f'<span class="clk tagc">{e(p["tag"])}</span>' if p.get('tag') else '')
    cards.append(f'''<article class="panel k-{p["k"]}" id="p{i+1}">
  <div class="frame">{pic}<span class="tc">{p["t"]}</span>{clock}</div>
  <div class="body">
    <div class="chips">{chips}</div>
    <h3><span class="n">{i+1:02d}</span>{('<span class="beat">' + p['beat'] + '</span>' + e(p['title'][len(p['beat']):])) if p.get('beat') and p['title'].startswith(p['beat']) else (('<span class="beat">' + p['beat'] + '</span>') if p.get('beat') else '') + e(p['title'])}</h3>
    {notecard(p)}<dl><dt>Picture</dt><dd>{e(p["screen"])}</dd><dt>Voice</dt><dd class="vo">{e(p["vo"])}</dd><dt>Sound</dt><dd>{e(p["snd"])}</dd></dl>
  </div></article>''')
decs = ''.join(f'<li id="d{n}"><span class="dn">{n}</span><div><div class="dt">{e(when)} · <span class="who w-{who.lower()}">{e(who.upper())}</span></div><b>{e(what)}</b><p>{e(why)}</p></div></li>' for n, when, who, what, why in DEC)
segs = json.dumps([[secs(p['t']), p['d'], p['k'], i + 1] for i, p in enumerate(P)])
st = lambda k: secs(P[LI[k]]['t']); en = lambda k: st(k) + P[LI[k]]['d']
loops = json.dumps([[st('open1'), en('close1'), 'Loop 1 · one day?', 1], [st('open2'), en('close2'), 'Loop 2 · can anyone drive it?', 2], [st('open3'), en('close3'), 'Loop 3 · it breaks', 3]])
tpl = open(os.path.join(os.path.dirname(__file__), 'template.html')).read()
out = tpl.replace('{{CARDS}}', '\n'.join(cards)).replace('{{DECS}}', decs).replace('{{SEGS}}', segs).replace('{{LOOPS}}', loops).replace('{{TOTAL}}', str(TOTAL)).replace('{{NPANELS}}', str(len(P))).replace('{{NBOX}}', str(sum(p['k'] == 'box' for p in P))).replace('{{RUNTIME}}', f'{TOTAL // 60}:{TOTAL % 60:02d}')
open('video/storyboard/storyboard.html', 'w').write(out)
print('storyboard', TOTAL, 's', len(out) // 1024, 'KB')
# the panels as data, for the animatic builder (../build_animatic.py)
json.dump([{k: v for k, v in p.items()} for p in P], open('video/storyboard/panels.json', 'w'), indent=1)
