# The script, rewritten panel by panel (29 Nov): one idea per panel, explain before you show off, and a single working day,
# Saturday 08:00 to 18:00. Applied by build.py after the older edits, so this is the version that counts.
# Each entry: title -> fields to set. 'vo' is the whole line, the time and the stake included. 'grade' is how much colour the
# footage gets: the game starts in black and white and the colour comes in as it comes together.
NEW_TITLES = {"8am: this video": "8am: the footage", "One web page: how three.js works": "How a web page draws 3D",
              "Underneath, it's wire": "The first version: a toy", "Action break: the tunnel": "Action break: version two",
              "The box of tricks": "The box of tricks", "Trick four: the things that never move": "Trick four: things that never move"}
FINAL = {
 "You, to camera: the challenge": dict(
  vo="This weekend, I set myself a challenge. Can I build a world-class Formula One game, in one day, using Claude? Eight in the morning till six at night. No code. No game engine. I'm the art director. Claude is the coder. Stay to the end and you can race it yourself. And honestly? It's incredible."),
 "Title card": dict(screen="Over the finished game playing underneath, darkened, as in the Golden Hour Ride. This Little Thing. / How I built a pro F1 game / with my friend Claude + Spacefast (logos) / One day. No code."),
 "8am: the footage": dict(clock="SAT 08:00",
  screen="TO SHOOT: you on camera, the original YouTube Short on a screen beside you; point at the camera position, the helmet, the tyre, the washed-out picture. Keep the Short brief and credit it. Then the chat, the one question typed.",
  vo="Eight o'clock, Saturday morning. Ten hours. It started with this. Old Formula One onboard footage. The camera on the driver's shoulder. The helmet. That front tyre. And the picture, soft and washed out, like a tape played too many times. I asked Claude one question: could we make a racing game in a web browser that looks like this? And we made a deal. I'm the art director: I look, and I say what's wrong. Claude writes the code. Then we test it, and go again."),
 "Why is it so watchable?": dict(clock="SAT 08:05", tag="FLASH FORWARD · FROM THE FINISHED GAME", fact=None,
  screen="The golden-ratio explainer over a real frame of the finished game in the tunnel (raw/demos-golden.mp4): a 1.618 : 1 bar, the four golden lines draw on; the horizon is traced in red and sits on the upper golden line; the tunnel's lines all run to one point, ringed, right on the golden point; a red NOT PLANNED stamp; then the four real tricks as four cards.",
  vo="Before we built anything, I wanted to know why this shot is so exciting. So here's a peek at where we ended up. I assumed some clever maths. The golden ratio, maybe. And look. The horizon sits on the golden line. The tunnel disappears right on the golden point. But nobody planned that. The real reasons are four simple tricks."),
 "Trick one: a low eye": dict(clock="SAT 08:10"),
 "Trick two: a very wide lens": dict(clock="SAT 08:15", gauge=["LENS", 92, 50, "°", 0], fact="OURS: 92° TALL, ABOUT 120° ACROSS · LIKE A GOPRO",
  screen="One continuous shot down the Spa straight (raw/camera/morph-lens): our 92° lens; from 3 s it narrows to 50°, a normal camera; the tyre and wheel swell to fill the frame and the trees stop rushing at the edges; it holds; then it snaps back wide. Gauge shows the lens angle, SAME CAR · SAME SPEED pinned.",
  vo="Trick two. The lens. Same car, same speed. Now I swap to a normal camera lens. Look at the edges. The trees and the kerbs stop rushing past. It feels slower, but it isn't. A wide lens stretches the edges of the picture, and the edges of your eyes are what feel speed. Ours is about a hundred and twenty degrees across. Like a GoPro."),
 "Trick three: blur that grows with speed": dict(clock="SAT 08:20"),
 "Trick four: things that never move": dict(clock="SAT 08:25", im="height", gauge=["CAR IN SHOT", 100, 0, "%", 0],
  screen="One continuous shot (raw/camera/morph-still): our view at speed; from 3 s the car vanishes and the camera floats on alone; it holds; the car snaps back. Gauge: CAR IN SHOT, SAME CAR · SAME SPEED. Then the tunnel lights flicking past.",
  vo="Trick four. The things that never move. The tyre. The mirror. The helmet. Same speed. Now I take the car away. You're just floating. Your brain measures speed against the things that stay still. Put the car back, and the world rushes past it again. None of that was a formula. Claude copied the spot where nineties teams bolted their cameras."),
 "Part one: art direction": dict(clock="SAT 08:30",
  vo="Part one. Art direction. Making it look like that footage. And at half past eight, it doesn't look like anything at all."),
 "How a web page draws 3D": dict(clock="SAT 08:35", im="wire", fact=None,
  screen="The explainer, for people who don't code, with no code on screen (raw/demos-threejs.mp4): a plain web page, words and a picture, like a magazine. It slides away and becomes a tiny film set: an empty stage; a cube as bare lines (A SHAPE), then painted orange (WEARING PAINT); a light switches on; we pull back to see a little film camera on set, pointing at the cube. Then the flip book: a flash, a photo drops into a strip along the bottom, the cube turns a little, another photo, up to SIXTY PHOTOS A SECOND. Then Golden Lap the same way: the whole scene as bare shapes, then painted.",
  vo="First, how do you draw a whole world inside a web page? Normally a web page is flat. Words and pictures, like a magazine. Claude used something called three.js. It's a free kit that lets a web page draw in 3D. Think of it as a tiny film set. First, an empty stage. Then you put things on it. Every object is a shape, wearing paint. Add a light, so you can see it. And a camera, to film it. Now the trick. Take a photo. Move everything a tiny bit. Take another. Sixty photos a second, and it moves, like a flip book. Golden Lap is exactly that. One stage, a camera on the car, and thousands of shapes, each one wearing paint."),
 "The first version: a toy": dict(clock="SAT 08:50", fact=None, im="wire",
  screen="The real first build, filmed (raw/early, raw/tricks/layers): the world in wire; then version 0.1 with no filter, in black and white: faceted trees, a navy car, the camera too high. Then the filter goes on and the same toy becomes footage, and the first colour bleeds in.",
  vo="Ten to nine. This is the very first version, twenty minutes in. Underneath, it's wire. Colour it in, and it's a toy. Paper trees. A car the colour of a school blazer. Then Claude said the thing that changed everything. Most of that old look isn't the car. It's the camera, and the tape. So every frame goes through a filter. Bend the lens. Smear the colour. Let a third of each frame bleed into the next. Same toy. Suddenly, footage."),
 "Action break: version two": dict(clock="SAT 09:05", screen="Eight seconds of version 0.2 flat out, the colour still washed out. No words.", vo="(none)"),
 "Looking: not quite": dict(clock="SAT 09:30", im="nosebefore",
  screen="Versions 0.1, 0.2 and 0.3 in turn, still pale: each note goes up as a card and is struck through as the next version fixes it. Then the helmet, circled: PERFECT. DO NOT TOUCH.",
  vo="Half nine. It looks like footage. But it doesn't look right. And this is the whole job: look, and say what's wrong. The camera was pointing at the ground. The car was navy, not black. The front tyre was too far away. Each note, Claude fixed in minutes, and we went again. And one note I only had to give once. The helmet is perfect. Don't touch it."),
 "Sixty dots make a circuit": dict(clock="SAT 10:00", im="aerialwire",
  screen="The explainer, built from the game's real 60 control points (raw/demos-track.mp4): the dots appear, one smooth curve threads through them, slices tick along it every 3 m, the tarmac and kerbs grow, then the famous corners light up. Then the climb from the cockpit to the whole lap below (raw/tricks/climb-wire).",
  vo="Ten o'clock. Eight hours left, and there's still no track. My idea: the best corners from the best circuits, in one lap. Here's how Claude built it. Sixty dots. One smooth curve through every dot. Chopped into slices, every three metres. Six metres of tarmac each side, and a kerb wherever it turns tight. Spa's swoop. Monza's long right. Monaco's tunnel. Four kilometres of road, from sixty dots."),
 "The box of tricks": dict(clock="SAT 10:30",
  screen="Three tricks, one picture each (raw/tricks): one tree turning, then the forest filling in around the car; the car flying apart into its pieces; the 21 painted textures as a sheet, ending on the crowd.",
  vo="Half ten. And the scenery? It's all tricks. Every tree is the same lumpy ball, copied three thousand times. The car is a hundred and thirteen boxes and tubes. And there isn't a single photograph in the game. Every picture is painted by code, right down to the crowd, which is coloured confetti."),
 "The sound is the speed": dict(clock="SAT 11:00",
  screen="The engine explainer, with the game's real engine as its sound (raw/demos-engine.mp4): one thin wave; a rev line that wanders, YOUR REVS; four lanes appear, LOW 5,040 · MIDDLE 6,130 · HIGH 10,090 · SCREAMING 11,500 RPM, each heard alone as it lights; a red rev needle sweeps 4,000 to 12,000 and the sound slides from lane to lane, each wave squeezing as it speeds up. Flat out, the shouted lines slam up; then black, and SORRY.",
  vo="Eleven o'clock. It looks right. But it sounds thin, and sound is half of speed. Here's the problem. A recording of a real car won't work, because you decide the revs. So Claude asked ElevenLabs for four short loops of an engine held steady: low revs, middle, high, and screaming. The game slides between them as you accelerate. (shouted) That engine isn't a real car! I described it in words! (engine cuts) Sorry."),
 "Part two: game mechanics": dict(clock="SAT 11:30"),
 "But nobody can drive it": dict(clock="SAT 11:35",
  screen="Over a twitchy keyboard lap: a key drawn as a switch, ON / OFF, beside a wheel turning smoothly through every angle. The first time on the board, 1:44.066. Four attempts at the steering, struck out in red marker.",
  vo="Twenty-five to twelve. Six and a half hours left. It looks incredible. And nobody can drive it. On a keyboard, a key is either pressed, or it isn't. Full lock, or nothing. A real steering wheel is everything in between. So the car twitches like it's scared of the road. Four goes at fixing it, and my first lap was one minute forty-four. A racing game you can't drive is a screensaver."),
 "So I raced with my bare hands": dict(clock="SAT 12:15",
  screen="The hands explainer (raw/demos-hands.mp4): two hands held up in a webcam frame; 21 dots appear on each, counting up; the two knuckle points light gold and a line joins them; the hands turn like a wheel, the angle readout and the car's wheel turning with them; fists close and the wheel's hub lights red, BRAKING. Then you, in the helmet. TO SHOOT: your real hands on the webcam (shot list C1).",
  vo="Quarter past twelve. So I gambled on a slightly silly idea. What if I just held my hands up, like a wheel? The webcam finds twenty-one points on each hand. Draw a line between your knuckles, and the angle of that line is the steering. Everything in between, at last. Squeeze your fists, and it brakes. If this didn't work, I'd just thrown away hours I didn't have."),
 "And it drives": dict(clock="SAT 13:30",
  vo="Half one. Four and a half hours left. And it worked. One minute forty-four on the keyboard. One minute, point three four, with my hands. So clever. For about an hour."),
 "But then my brother tried it": dict(clock="SAT 14:15",
  vo="Quarter past two. So I got my brother to try it. And it was horrible to watch. Too sensitive. Too abrupt. The car in the wall, again, and again. Clever? Yes. Usable? No. He did have one good idea though. Squeeze your fists to brake, like you would on a real wheel. So we built that, calmed the steering down, and added a Beginner mode where the car sorts out its own speed. Better. But still not something you'd hand to your mum."),
 "But then it breaks": dict(clock="SAT 15:00",
  screen="The clock goes red at 15:00. Mid-lap the wheel goes level, COASTING on screen, the car runs on without the driver into the barrier. TO SHOOT or staged (shot list C2).",
  vo="Three o'clock. Three hours left. And then the steering started dying. Every few laps, the car just carried on without me."),
 "So Claude built a black box": dict(clock="SAT 15:20",
  vo="Twenty past three. Claude guessed my laptop was overheating. Wrong. Then that my arms were tired. Also wrong. It can't see my camera, and it can't watch me play. So it built a black box, like a plane's flight recorder: a panel that writes down everything the steering does. One screenshot later, there it was. Every couple of minutes, the tracker handed back a hand with no fingers. Fixed."),
 "So your phone is the wheel": dict(clock="SAT 16:00",
  screen="TO SHOOT: scan the code, the phone becomes a wheel, the car turns on the projector as the phone tilts (shot list B2, D3). Graphic: an arrow showing which way is down inside the phone, tilting as the phone tilts.",
  vo="Four o'clock. Two hours left. Hands were clever, but hard work for anyone else. So we used the thing everyone already has in their pocket. Scan a code, and your phone becomes the wheel. It always knows which way is down, so tilting it is turning the wheel. Touch the screen to brake. And when the lap's done, tap GO AGAIN from across the room."),
 "Part three: community": dict(clock="SAT 16:30"),
 "Online, with a leaderboard": dict(clock="SAT 16:35",
  screen="The finished game's leaderboard footage while the problem is set up, then the Spacefast explainer (raw/demos-spacefast.mp4): sf publish typed, and the address golden-lap.space.fast; laps flying in from four cities onto one board; day tabs, today's fresh board; a challenge link and a friend racing your ghost; the phone and laptop finding each other through Spacefast, then talking directly. End card: Claude writes the game. Spacefast gives it a home.",
  vo="Twenty-five to five. It drives. But a racing game with nobody to race is lonely. My note from the very first hour: one lap, about a minute, and a leaderboard for the whole world. Call it the Golden Lap. This is where Spacefast comes in. One command, and the game is online, at its own address. Behind it, a database. One board for the whole world, and a fresh one every day. Your best lap is saved as a ghost car, so you can send it to a friend, and they can race it. And when you scan the code, Spacefast is how your phone finds the game. Claude writes the game. Spacefast gives it a home."),
 "So I asked for a paper, with mockups": dict(clock="SAT 16:55",
  vo="Five to five. And when I ran out of ideas, I did what I'd do with a design team. I asked for a paper. What else could we do? Write it up, with mockups. Nine ideas, each one drawn in the game's colours, and an order to build them in. I read it. Love it, let's go. Most of what you're about to see came from that one paper. I don't write code. I ask for options, and I choose."),
 "Rain, by taste": dict(clock="SAT 17:15",
  vo="Quarter past five. Forty-five minutes left, and it's always sunny. My first note on the rain: it's bad. Look at how we did it in my cycling game. So Claude read that code, and borrowed it. Then puddles. They don't look like puddles, there's no reflection. So it put a second camera upside down, under the road, to film the reflection. Still too many puddles. Half as many. Five notes, five fixes. That's not code. That's taste."),
 "A different sky every day": dict(clock="SAT 17:35",
  vo="Twenty-five to six. Should the leaderboard start again every day? Now there's today's lap: the same circuit, under a different sky every day, the same sky for everyone in the world. And because the weather comes from the date, the game knows what's coming. So it shows a forecast, like the telly."),
 "And the last hours: final notes": dict(clock="SAT 17:50",
  screen="The clock red, the last ten minutes ticking. Three last note cards over full-speed footage, each answered: lens smudges in the game; the front tyre pinned to the road at Eau Rouge (before and after); the Spacefast banner going by as a blur, then gone.",
  vo="Ten to six. Ten minutes left. Last notes. The smudges on the lens: put them in the game. At Eau Rouge, the front tyre looks like it's floating: pin it to the road. And the sponsor banner I wanted? Cut it. At two hundred and eighty, nobody can read it."),
 "The clock runs out": dict(clock="SAT 18:00",
  screen="The clock hits 18:00, TIME'S UP, and freezes. Over full-colour action: the game so far, every milestone ticked. Small caption: under a day of work, spread over a few evenings.",
  vo="Six o'clock. Time's up. Ten hours. A Formula One game that looks like old tape, that you drive with your phone, or your bare hands, online, with a leaderboard for the whole world. Is it world-class? I'll let you judge. But I know two people who'll tell me."),
 "Payoff: back to the tape": dict(
  vo="My job was taste. Claude's was code. None of it needed me to write a line. It needed an eye, the patience to keep saying not quite, and a brother willing to crash a lot. The link's below. My daughters' times are on the board. Come and beat them."),
}
# how much colour each panel's footage has: black and white at the start of the build, full colour once it's finished
GRADE = {"The first version: a toy": "bw", "Action break: version two": "half", "Looking: not quite": "half", "Sixty dots make a circuit": "half",
         "The box of tricks": "half", "The sound is the speed": "half", "Part one: art direction": "bw",
         "Part two: game mechanics": "mid", "But nobody can drive it": "mid", "So I raced with my bare hands": "mid", "And it drives": "mid",
         "But then my brother tried it": "mid", "But then it breaks": "mid", "So Claude built a black box": "mid", "So your phone is the wheel": "mid"}
for p in P:
    if p['title'] in NEW_TITLES: p['title'] = NEW_TITLES[p['title']]
for p in P:
    f = FINAL.get(p['title'])
    if f:
        for k, v in f.items():
            if v is None: p.pop(k, None)
            else: p[k] = v
    if p['title'] in GRADE: p['grade'] = GRADE[p['title']]
