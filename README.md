# actual

Private home for actual, an experimental audiovisual alias. Each piece lives in its own folder.

## Drift field

A touch-pad drone instrument for a phone, in `drift-field/`.

- Left to right picks a small whole-number ratio of the base pitch. No number above 6.
- Height sets how fast the tone beats, from steady to 8 a second.
- Space turns the square into a room four metres across, with a listener you can drag, set circling, set roaming, or send along a path you draw.
- The head can be turned by its knob, or set to face the way it travels.
- Waveform, FM, base pitch and wander are under the square. Each tone has its own volume.
- Record captures what you hear as it happens. A take can be saved or shared from the list at the bottom. The phone records AAC. Recording the square as video along with the sound is an option, off by default.

It is one self-contained page with no dependencies. `manifest.webmanifest`, `sw.js` and the icons make it installable to a phone's home screen and usable offline, once it is served over https.

On every page the square stays on screen, and a bar of buttons at the bottom opens the controls, one window per aspect. A ? in each window shows the explanations.

## Drift + drums

A steady kick with tones that swell in ratio with it, in `drift-drums/`.

- The beat is the base pitch divided down by 64, 128 or 256. At a base of 220 Hz and 128, that is 103 beats a minute.
- The kick is a sine a chosen number of octaves below the base. It runs on oscillators alone, with no timers.
- On the square, across is pitch ratio and up is swells per beat: steady, 1/4, 1/2, 1, 3/2, 2, 3, 4. Each swell peaks on the kick.
- Wander lets each tone's swell run a little fast or slow, so it slides against the kick. A phase reset puts the swells back every 4, 8, 16 or 32 beats, or never.
- FM comes as colour (a multiple of the tone's pitch) and wobble (a ratio of the beat). Reverb and hiss have their own switches.
- The listener, volume per tone and recording work as in Drift field. The head makes one trip every 4, 8, 16, 32, 64 or 128 beats.

It installs to a home screen the same way, from `/drift-drums/`.

## Drift textures

Everything in Drift + drums, plus one stream of short hits locked to the kick, in `drift-textures/`. Eight knobs take the stream from rain to a sizzle to a drum break.

- The square, the kick, FM, the listener, reverb and hiss are the same as in Drift + drums, and the stream runs on the same clock.

- Grid cuts one kick interval into steps, from 1 step in 4 kicks to 2048 steps a kick, so the hit rate is always a whole-number ratio of the kick.
- Hits, Steps and Phase make a Euclidean rhythm on that grid: the hits are spread as evenly as the steps allow, after Toussaint, "The Euclidean algorithm generates traditional musical rhythms".
- Swing plays every second step late, as on an MPC: 50% is straight, 66% a triplet feel, 75% the limit. It needs an even number of steps a kick.
- Chance slides the timing from the grid toward hits that fall at random, at the same average rate. Rain and Sizzle sit at 100%.
- Size, Variety and Ring set what each hit is: tick to drum, alike to unlike, noise to pitch. The pitches are the base, its fifth and their octaves.
- With Loose at 0 and Ring up, a fast grid turns the pattern into a tone. Steps sets its pitch and Hits picks its loudest harmonic.
- The stream runs in an audio worklet, and on the page thread where a worklet will not load. A switch takes it in and out. Recording works as in the other two.

It installs to a home screen the same way, from `/drift-textures/`.

## Drift origin

Drift textures with two changes, in `drift-origin/`.

- The origin of the square can be dragged to any crossing of its grid. Right of it the pitch ratios run 1/1, 6/5 ... as before. Left of it they turn upside down: 5/6, 4/5 ... down to 1/3. Above it the swells peak on the kick. Below it the same swells run in opposite phase.
- Tones keep their place on the square when the origin moves, so dragging the origin changes every tone at once. A tap on the origin places or removes a tone there.
- The stream is made of slaps and drips. A slap is noise shaped by the hand, with second contacts a few milliseconds on and a low thud from what it lands on. A drip is an air bubble sounding in water, after van den Doel's model of liquid sounds: Minnaert pitch for its radius, a damped ring, and a pitch that climbs.
- Wet runs from a dry slap to a drip, with slaps that splash in between. Size runs from a fingertip or a fine droplet to a flat hand or a fat drop.
- The square stays on screen. A bar of buttons at the bottom opens the controls, one window per aspect (Levels, Beat, Tones, Origin, Space, Textures, Takes); a ? in each window shows the explanations.
- The origin can travel the way the head does: Still, Circle, Roam, or a path you draw by dragging it, with one trip every 4, 8, 16, 32, 64 or 128 beats. Every tone changes as the origin reaches a new crossing. Clear the path, in the Origin window, stops the origin where it is so a new path can be drawn.
- Length sets how long the stream runs before it repeats: 1, 2, 4 or 8 turns of the pattern, which is 4, 8, 16 or 32 kicks at 16 steps and 4 steps a kick. Three rules say how the turns differ. Drift: each turn copies the one before and changes one small thing, picked by chance, then the whole starts over from the plain pattern. Walk: each later turn is the plain pattern with one small change, one place earlier each turn. Fuller turns: every second turn has one more hit, every fourth two more, the eighth three more, each a Euclidean rhythm in its own right. Drift and Walk never shift the large and middle hits, so those keep their places against the kick.

It installs to a home screen the same way, from `/drift-origin/`.

### Putting it on a phone

The page has to be served from a web address. GitHub Pages does that from this repository if the repository is public, or if the account has GitHub Pro. A Pages site is public on the internet even when its repository is private.

1. Settings, Pages, deploy from branch `main`, folder `/ (root)`.
2. Open `https://<account>.github.io/actual/drift-field/` on the phone.
3. Add it to the home screen from the browser's share menu.

### Earlier versions

`drift-field/earlier/` keeps two candidates that came before the pad.

- `first-field.html`: voices that sample a pool of ratios by themselves, with hold and let go.
- `sliders.html`: a few tones, each with pitch, fine, volume and wander sliders.

## Drift hands

The square, tones, origin and kick of Drift origin, with the stream of textures replaced by four pads to play by hand, in `drift-hands/`.

- Four pads: Thud, Slap, Tick, Drop. Hold a pad and it plays its rhythm, in time with the kick. Lift the finger and it stops.
- The number beside a pad is how many hits it spreads over a bar of four kicks, as a Euclidean rhythm hung on that pad's own place in the bar: thud on the one, slap on the two, tick on the off-beat, drop just before the next kick. At 0, each touch is one hit.
- Where the finger is across the pad picks the sound: five pitches for the thud, clap through snare to rim for the slap, closed to open for the tick, seven pitches for the drop. The higher the finger, the harder the hit.
- Try, Keep, Erase. With Keep, what is played goes into a loop of 4, 8, 16 or 32 kicks. A longer loop starts as the shorter one repeated. With Erase, holding a pad rubs out what the loop holds as it passes.
- The loop keeps where the finger was, not the hits, so a pad's number, its turn in the bar, the swing and the steps a kick can all be changed afterwards.
- The square and the pads stay on screen. A bar of buttons at the bottom opens the controls, one window per aspect.

It installs to a home screen the same way, from `/drift-hands/`.

## Drift screw

Drift hands with its four synthesized pads replaced by one recorded loop to slow and cut, in `drift-screw/`.

- One loop plays round and round, locked to the kick. It is slowed the way tape is, so its pitch falls with its speed. A 137 beats a minute break against the 103 kick plays at three quarters speed, about five semitones down.
- Load a loop of your own from the device. It is read in the browser and kept in the browser's storage; it is never part of this site. Until then the page plays a plain break it makes itself.
- The four pads are the four quarters of the loop, with its sound drawn on them. Hold a pad and the loop cuts to the place under the finger, again on every hit of that pad's Euclidean rhythm. Let go and the loop carries on where it would have been.
- Lower on a pad plays the cut slower: 3/4, 2/3 or 1/2 of the loop's speed.
- Tone, Grit and Wobble: a low-pass filter, an old sampler's bits and clock, and tape that does not run quite steadily.
- Try, Keep, Erase, as on Drift hands: what is played can be kept and repeats every 4, 8, 16 or 32 kicks.

It installs to a home screen the same way, from `/drift-screw/`.

## Drift catch

The square, tones, origin and kick of Drift origin, with a drum beat that is grown out of a drone and caught, not programmed, in `drift-catch/`.

- One bar of sound plays round and round in time with the kick. Its spectrum never changes: pink from bottom to top, with a struck ring at each harmonic of each tone on the square.
- What a pattern changes is only when each band's partials arrive. Where a band arrives together there is a hit. Where it arrives whenever, that band is drone. So every hit is made of drone that is no longer there.
- The page plays the kept bar, then an offer: the kept bar with a hit added, taken away, or shifted a step. Touch the picture while the offer plays, or during the bar after it, and the offer becomes the kept bar. Leave it and it is dropped. Back returns to the bar kept before.
- The energy of a band is fixed, so only some rhythms can be had whole: one hit, or hits spaced evenly. Any other rhythm leaks onto other steps as quieter hits that were not asked for. The picture shows them as small grey squares.
- Condense is the share of each band that keeps to its steps. Spread is how long a hit takes to arrive: a click in the middle, falling like a struck skin to the right, rising like a drip to the left. Tuned is how much of the sound sits on the tones' pitches.
- Offers come every 2, 4 or 8 bars, with 1, 2 or 4 changes each. Hold stops them.
- The loop can be 1, 2, 4 or 8 bars long. The kept bar plays in every bar of it, so an offer that is kept is heard in the next bar and every bar after. The last bar is the turn: the kept bar with a few changes of its own, which follows the kept bar when that changes. A loop of eight has a lesser turn at bar four. A turn gets an offer every other time it comes round. The small boxes over the picture are the bars of the loop, with the turns standing taller.
- Drone sets how loud the part of the bar that is not hits is, for hits in a quieter bed.
- Bright sets how much of the drone's top end is let through. At full the drone is pink, which the ear takes as hiss; lower, it darkens. The hits keep all of their top end whatever it is set to.
- Start over goes back to drone with one hit. Start from a plain beat puts a low hit on steps 1 and 9, a mid hit on 5 and 13 and a high hit on the four off-beats, so the three sliders have a kit to work on at once.

It installs to a home screen the same way, from `/drift-catch/`.

## Drift canon

The square, tones, origin and kick of Drift origin, where a dot can also be a break: the loop of Drift screw, read at a ratio of its speed, in `drift-canon/`.

- Set "Place a" to Break and touch the square. A square dot is a break; up to four at once. Round dots are tones, as before.
- A break's column is its speed against the loop locked to the kick, and its pitch moves with its speed, the way tape does. On 1/1 it is the locked loop. On 3/2 it runs half again as fast and a fifth up. On 2/3 it drags a fifth down. So the breaks are in tune with each other and in polyrhythm at once.
- A break that is not on 1/1 runs ahead of the locked loop or falls behind it. Its row is how often it snaps back to where the locked loop is: every 4 beats, every 2, every beat, up to 4 times a beat. On the grid's bottom row it runs free until the tones' phase reset. Below the origin it snaps off the beat.
- The origin sits in the middle to begin with, so the columns to its left are the slow ones: 5/6, 4/5, 3/4, 2/3.
- Under the square is the loop's sound from start to end, with a line where each break is reading it.
- It shares its loop with Drift screw: a loop loaded on either page is the loop on both. Tone, Grit and Wobble are as on Drift screw. Each break has its own volume in the list with the tones.

It installs to a home screen the same way, from `/drift-canon/`.

## Drift fuzz

Drift catch with two simulated guitars over the tones, and a choice of what notes the square holds, in `drift-fuzz/`.

- **Guitars.** Two of them, one to each side, with a string for each tone on the square, tuned to it. A string is a loop of delay one cycle of its note long, which a pick fills with a burst of noise (Karplus and Strong's method). Each guitar goes through a backwards reverb, then an overdriven amplifier, then a speaker, in that order, so the amplifier is handed a smear of notes that are not quite in tune and what it makes of them does not settle. A tremolo arm bends each guitar flat and back once in two bars, the second guitar a third of a cycle behind the first.
- **Amp** chooses what goes into the amplifier: the strings, the tones in their place, or both. **Pick** is how the strings are picked. Strum and Arp put the picks on a ring, a Euclidean rhythm of so many hits spread over so many steps and turned, sixteen steps to a bar: Strum picks every string at each hit, with down strokes on the even steps and up strokes on the odd ones, and Arp picks one string at each hit, up through the strings and back, the second guitar starting from the top. Swells picks each string once a swell of its own tone, so the rows of the square set the rhythm. Pressing Amp or Pick at the left of the window chooses whose sliders show. **Try** sets one of three starting points: Wall, Haze, and Tones in. Then Gain, Blur (how much goes through the backwards reverb), Glide (how far the arm bends) and Tone. The guitars' level is with the other levels.
- **Notes.** The columns can hold Small ratios (the set the other pages use), Wider top (9/4 and 8/3 added above the octave), Sevens (8/7, 7/6, 9/7, 12/7, 7/4, 7/3), Pentatonic, Minor pentatonic, Pentatonic Egyptian (1 2 4 5 b7), Pentatonic Dorian (1 2 b3 5 6), or Blues minor (1 b3 4 b5 5 b7, with 7/5 for the blue note). Left of the origin every ratio turns upside down, as before. Changing the set sends each tone to the nearest note of the new one.
- **Tuning.** Just leaves each note on its ratio. Piano shifts each to the nearest of twelve equal steps, and the columns then show steps from the base. With the tones sent through the amplifier, a tempered major third beats 8.7 times a second at a base of 220 Hz, where the just one holds still.
- The bar starts with its drone lower and darker here, since on this page the guitars fill the top.
- The beat is caught as on Drift catch, and its drone rings at the tones' pitches in whichever tuning is chosen. A first visit starts from the bar last kept on Drift catch.

- **Change** (in the Tones window) is a change of chord: choose one set of notes and then another, and the square goes back and forth between those two at the bar line, every 1 to 64 bars. A bar is four kicks, counted from the start of the sound, and the control counts down to the next change. On the pages with scenes, scenes leave the notes alone while Change is going. Each tone goes to the nearest note of the other set and comes back to where it was; the strings go with it. Drift ring and Drift bliss have it too.

It installs to a home screen the same way, from `/drift-fuzz/`.

## Drift ring

Drift fuzz with the caught bar replaced by drums on a ring, and a second kick, in `drift-ring/`.

- **The rings.** Four rings of steps turn together, sixteen steps to a bar: a giant one of 32 to 128 steps, and three smaller ones nested in it, each carried round on the hand of the one outside it. Each holds a Euclidean rhythm (so many hits spread as evenly as its steps allow, turned as far round as you like), and each has its own instrument: a low skin on the giant ring, then a shaker, a block of wood, a snap. The skin is tuned to the lowest tone on the square and the wood to the highest.
- **Caught and thrown.** The rhythm is at some depth in the nest. It stays a lap at least. Then, each time the ring it is in comes round, Eject is the chance it is thrown out, and Pull is how often that throw goes further in, not back out. Nested, every ring from the giant one in to the one it is in sounds, so deeper is fuller. Alone, only the ring it is in sounds.
- **The picture** shows the four rings one inside the other, the giant one outermost, turning like records under one needle; a hit sounds as its dot comes under it, and the lit rings are the ones sounding. A finger on a ring strikes that ring's sound at once and brings the rhythm to it, where it stays while the finger is down and for two bars after. Sliding in or out goes from ring to ring. Winding round the centre adds hits to the ring under the finger, or takes them away. Lanes shows the same four as rows. Hold keeps the rhythm where it is with no finger down.
- **Sound.** Any ring can play one of Drift catch's hits in place of its own instrument: a burst of noise in one of eight bands, low to high, that rings on at the pitches of the tones. The page has Drift catch's own maker put one band's energy into a single hit, cuts it out, and hands it to the drums; Tuned and Spread shape it as they did there. Two of the rings start that way.
- **Grit** is the old sampler from Drift screw, on the drums and the Knock kick together: fewer bits, a coarser clock, some drive.
- Swing plays every second step late, as on Drift textures.
- **Kick.** Thump is the long soft one the other pages have. Knock is short, round and dry, with a quick fall in pitch at its front and every second hit a little softer, in the manner of minimal techno. Both stay on the base pitch, octaves down.
- The guitars, notes and tunings are Drift fuzz's. A first visit starts from Drift fuzz as it was left.

It installs to a home screen the same way, from `/drift-ring/`.

## Drift strike

Drift ring with three things more, in `drift-strike/`. Drift ring itself is kept as it was.

- **Scenes.** A scene is everything as it is set: the rings, the kick, the guitars, the levels and the notes. The buttons under the square are the scenes kept, up to four: + keeps the present setting as a new scene, a number switches to that scene at once, and each remembers how it was left. Roam, beside them, has the page switch scenes by itself at every fourth bar line, often enough that it stays in each about as many bars as it says.
- **The kick's ring.** The Knock kick has a ring of its own, outermost in the picture: four of sixteen is four on the floor, two of sixteen is half time, three of eight is the three-against-two of a great deal of dance music, none is no kick. Touch it to strike it; wind it for more hits or fewer.
- **What a ring plays.** With a ring chosen in the Ring window, a row of four buttons sets what it plays: its own drum; Catch, one of Drift catch's hits; Bass, the lowest tone brought down by whole octaves until it lies between 55 and 110 Hz, or walking up through the tones and back, one a hit; Stab, the tones struck as one bell-like chord that fades, or one tone a hit, lifted by whole octaves until the lowest lies between 220 and 440 Hz. Both sit in the same place whatever the base, and the Knock kick is never tuned below 40 Hz. A first visit starts at a base of 120.
- The tones still sustain as a drone under all of it; the bass and the stab are voices beside them, not in their place.
- A first visit starts from Drift ring as it was left.

It installs to a home screen the same way, from `/drift-strike/`.

## Drift bliss

Drift canon with Drift fuzz's guitars: tones, guitars and breaks on one square, for slow hazy breakbeat music, in `drift-bliss/`.

- **Breaks on the square**, as on Drift canon. Choose Place a Break and touch the square: a break is a square dot that plays your loop. Its column is its speed, as a ratio of the loop's own; its row is how often it snaps back into step with the kick. Up to four at once, all reading the one loop.
- **The loop** is your own file, loaded from the Loop window, and is shared with Drift screw and Drift canon on this site. With none loaded, a stand-in break made in the page plays. Tone, Grit and Wobble are the old sampler and tape from those pages.
- **Guitars**, as on Drift fuzz: a string for each tone (not for the breaks), through a backwards reverb, an amplifier and a speaker. They start at Haze here: each string picked with its own tone's swell, the amplifier close to clean.
- Note sets and tunings are Drift fuzz's. A break keeps its exact ratio whatever the tuning, so it stays in step.
- A first visit starts from Drift canon as it was left, breaks and all.

It installs to a home screen the same way, from `/drift-bliss/`.

## Drift bliss strike

Drift bliss with three rings beside the breaks, and scenes, in `drift-bliss-strike/`. Drift bliss itself is left as it was.

- **Three rings**: a kick, a bass and a stab, each a Euclidean rhythm on its own ring of steps, sixteen steps to a bar. They are drawn as three rows under the loop's picture, each with a line moving through it. Touch a row to strike its sound; slide along it for more hits or fewer. The Rings window has the rest: steps, turn, level, and swing for all three.
- **Kick.** Knock is short, round and dry and follows its ring: four of sixteen is four on the floor, three of eight is three against two. Thump is the long soft one from the other pages, steady on every kick.
- **Bass** plays the lowest tone on the square, brought down by whole octaves until it lies between 55 and 110 Hz, or walks up through the tones and back, one a hit, the chord brought down with it.
- **Stab** strikes the tones as one bell-like chord, or one tone a hit. Register is where it sits whatever the base: as the tones, or the chord moved by whole octaves until its lowest tone is low (110 to 220 Hz), in the middle (220 to 440) or high (440 to 880). Length runs from a short stab to chords that hang for a second and a half.
- **One at a time.** The breaks are one drummer cut between places, not several drummers at once (Loop window, Breaks). At each snap a break takes the drummer, from where the locked loop has got to, and keeps it until another break snaps. If two snap on the same instant, the one that snaps less often takes it; breaks on the same row take it in turn. The break that has the drummer is drawn solid, on the square and on the picture of the loop, and the others faint. All at once is the page as it was: every break sounds together, and they share the loop's level.
- **Hold** is how much of its period a break keeps the drummer: whole, or down to an eighth, with rests after it. A break on the bottom row has no period and plays in the rests.
- **Bounce on** says which snaps drop a bounce: every snap, or only the last of each two, four or eight, so the bounce is a fill and the breaks read on the rest of the time.
- **Try** sets several of these at once: Chop (one at a time, no bounce), Gaps (the same with Hold at a half), Fills (one at a time, a bounce on every fourth snap, a short snippet) and Pile (all at once, a bounce on every snap).
- **Level and distance.** The loop's level runs twice as high as it did. With the head on, a break's level falls with distance a third as fast, in decibels, as a tone's does.
- **Bounce**, from the MATLAB pieces this page's player once made (Loop window, Gravity). At nothing a break reads on between its snaps, as on Drift bliss. Up from there, every snap drops a snippet like a ball: it plays, then again and again from its start, each repeat cut shorter by the same ratio (`padding = orig*2^(-grav/K)`) and a little quieter, until a repeat is too short to hear or the drop has run three of the break's periods. Drops overlap. A break's row is how often it is dropped; cuts land on the loop's zero crossings. The snippet's length, the rate of shrinking and the rate of fading come from the same sums of beat numbers the scripts used, a different one for each of the four breaks.
- **Sign.** Each break is plain, minus or plus, set in the Loop window and shown inside its square. Minus takes each repeat's own reversal, left and right swapped, away from it (`bouncey - fliplr(flipud(bouncey))`); plus adds it. With Gravity at nothing, a signed break treats each stretch between two snaps as one piece.
- **Against the pile**, for All at once. Four things keep the drops from smothering each other. Fade is how fast a drop's repeats grow quiet: slowly, as the scripts' lead did; as their drums did; or one repeat or two. Duck is how far a break's new drop pushes its earlier drops down, from not at all to cutting them. Entries, staggered, bring each break's drops in an eighth of a kick after the break before it, as the lead, side and bass came in. And the pieces of one break together are always held to the loudness of that break played plain.
- **The guitar on the square** is the two guitars, to hold and slide. Across is where they sit between left and right: in the middle one is to each side as before, and towards an edge the two close up on that side. Up is more Gain, Blur and Glide and a darker Tone; down is cleaner, drier and brighter. The height it starts at is the sound the page starts with, and the sliders in the Guitars window follow it and can still be set one by one. A touch that does not slide switches the amplifier off and on; the guitar is drawn hollow while it is off. Where it lies over a tone or a break, the nearer of the two takes the touch.
- **Scenes.** A scene is everything as it is set: the three rings, the kick, the guitars and where they sit, the loop's level, speed, tone, whether the breaks play one at a time, and the bounce with its fade, duck and entries, the levels and the notes. The buttons under the rows are the scenes kept, up to four: + keeps the present setting as a new scene, a number switches to that scene at once, and each remembers how it was left. Roam has the page switch scenes by itself at every fourth bar line. The tones and breaks on the square are not part of a scene.
- A first visit starts from Drift bliss as it was left, breaks and all; with nothing left, at a base of 120.

It installs to a home screen the same way, from `/drift-bliss-strike/`.

## Drift monotonous

The drone, the guitars and one drum figure that is never varied, in `drift-monotonous/`. After Jaki Liebezeit of Can, who was told "you must play monotonous" and did.

- **One figure, in two rings.** The drums: a kick, a skin, a block of wood, a snare (or a snap) and a shaker. The band: the stab, the guitars' picks (Fuzz) and the bass. Drums and Band, under the figure, choose which ring's lanes show, so each lane is tall enough for a thumb; both rings go on playing. Four steps to a kick. It plays as it stands until it is changed. There are no fills and no breaks.
- **Every row goes round by itself.** A row is a cycle of its own length. Rows of different lengths slide against each other, so no two bars need be alike though no row ever changes, and the line under the figure says how many bars pass before the whole of it comes round. Each row is cut into groups of two and three steps, shaded in turn.
- **New** makes another set of the lanes that are showing and leaves the other ring alone. For the band it writes the bass to go with the kick as it stands and gives the guitars one to three picks a cycle. **Back** returns to the figure before. One bar: every row sixteen steps. Two bars: the second bar is the first with two or three things changed. Uneven: the kick, the snare and the bass keep to the bar, and the skin, the wood, the shaker, the stab and the guitars each get a length of their own. Mixed is two bars or uneven by chance.
- **Backbeat**, the default kind of new figure, is a bar of sixteen steps drawn from the usual odds of a drum kit. The snare is on two and four. The kick is on one and in one to three other places, most often three, the half-beat after three and the half-beat after two. The shaker plays eighths, sixteenths, the offbeats or the beats. The skin and the wood are extras and are often left out. Sometimes a second bar follows with one thing changed. The band is drawn the same way: the stab is likeliest on every beat (four on the floor) and the guitars likeliest on the offbeats (the skank), six times in ten each with Stray in the middle and every time with Stray at nothing. **Stray** (Beat window) is how far New keeps to those odds: at nothing it takes the likeliest thing every time, which is the plainest beat there is; in the middle it draws from the odds as they stand; further up the odds flatten, and extras and second bars come more often. Every weight is raised to the power 1/T before a draw, T running from 0.01 through 1 in the middle to 3. The odds are a rough estimate of common practice, not counted from records. A straight bar is shaded a beat at a time, beats two and four.
- **Floor**, under the figure, puts the kick on every beat, all four alike: four on the floor. The figure's own kick row is kept underneath and comes back when Floor is let go, and New goes on rolling it unseen. Changing a step of the kick's row while Floor is on makes the four the figure's own kick row, with the change in it. With Floor on, New band puts the bass on the offbeats, between the kicks, about half the time, and a new backbeat's shaker is likeliest on the offbeats too.
- **Touch a lane** and its row opens in the editor as big pads, four to a line. A line is a beat, numbered down the side, so a backbeat is the first pad of lines 2 and 4; a row longer than a bar has a button for each bar. Each touch on a pad is one change: a ghost, a hit, an accent, nothing (the kick has no ghost). Small letters in a pad say what else falls on that step, for the rows whose cycle goes into this one a whole number of times. The pad being played is outlined. Clear empties the row and Back undoes the last touch. Touch a row's name, at the left of its lane, to hear its sound.
- **Every step is a column** standing on the floor of its lane: a stub where there is nothing, a short column for a ghost, a taller one for a hit, the whole height of the lane for an accent.
- **The bass is a line.** Its row is taller, and a note's column is taller the higher it sounds. Its notes are its lowest note, which is the lowest tone on the square brought down to between 55 and 110 Hz, then every pitch the columns hold in the octave above that, then the octave: eight notes with the first note set, and they follow the note set and Change. In the editor its notes are buttons above the pads, in Hz: choose one and touch a pad to put it there, or touch a pad that has it to take it away. New band writes a line of two to four notes: the lowest on the first step and most of the kick's steps, the fifth, the octave and one other on the rest.
- **Scenes**, in the row under the figure. A scene is everything that makes a section: the figure; the tones (which there are, where, how loud, their wave, swell, wander and FM); the notes (the set, Western tuning, the second set and its Change); the origin and the head, each with where it is, how it travels and its own path; and how the kick, the snare, the guitars and the levels are set. The old tones fade out as the new ones fade in. The base, and so the tempo, is the same in every scene. + keeps how everything is now as a new scene, up to four. × forgets the scene you are in. Each scene remembers how it was left.
- **A change waits for the line.** A touch on a scene's button is kept until the next bar line, and the button blinks until then. A second touch on the waiting scene sends it at once; a touch on the scene you are in calls the wait off. The drum engine is handed the new figure marked with the step of the line and holds it until that step, so the figure changes exactly there; the rest of the page changes within a twentieth of a second before it.
- **The Form window** (the button at the end of the scenes row) is where a piece is put together. Scenes change by hand, by the form, or by Roam. The form is a row of pads, each a stretch of 1, 2, 3, 4 or 8 bars holding a scene; touch a pad and it takes the next scene, touch the dashed pad after the last to add one. With The form chosen the pads are played in order and round again. **Capture** writes the form from what you play: press it, change scenes by hand, each change lands on a pad's edge and is written down, and when you press it again what you played goes round. **Fill** puts a short run on the snare, the skin and the wood in the last beat, or the last half bar, before a change, drawn afresh each time; the shaker rests for it. By hand, a change can wait for the next bar, the next pad's edge, or nothing. Roam's numbers are here too: 3, 4, 6, 8, 12, 16, 24 or 32 bars; 3 and 4 are exact, the others are drawn afresh each time between half and one and a half times the number, in whole threes for 6, 12 and 24 and in whole fours for 8, 16 and 32.
- **Snare**, in Levels, is the fourth row's level over the other drums: seven times its square, so the default of 70% is nearly three and a half times. The drums' own ceiling is at 2 so that it comes through whole, and what leaves the limiter is bent over gently above 0.7 and never passes 0.93, so a loud snare's front is not cut square by the phone.
- **Catch** is what the Fuzz row plays now, in place of the guitar strings: Drift catch itself, that page's own table maker and reader. One bar of sound, pink noise with a ring at each tone on the square and its first harmonics, is read round in time with the kick. Its spectrum never changes; the Fuzz row says when its bands arrive. On a step of the row the middle bands arrive together, and that is a hit; the rest of the bar is drone. A ghost gathers only the upper bands, an accent all but the lowest. A row of sixteen steps is one table; a longer row, or one that does not divide the bar, is a few, handed over ahead of each bar line. The sliders are Drift catch's own: Condense, Spread, Tuned, Drone and Bright. Tuned goes further than on that page: its first half is the whole of Drift catch's slider, and past the middle the floor between the rings goes down, the rings narrow, and the bands with no tone in them are turned down. The lowest band is left out and the next turned down, because the kick and the bass live there on this page. The amplifier is still there, Tones in still puts the tones through it, and Wall, Haze and Twang bring the strings back.
- **Octave** is the stab's Register under a plainer name: which octave its chord sits in, as the tones or with its lowest note from 110, 220 or 440 Hz. It, Length, Shimmer and Soft are together in the Beat window.
- **The stab runs from bell to bowl.** Length now reaches 8 s. Shimmer gives every partial a twin a little higher, so the two beat slowly, each pair at its own rate. Soft is a slower strike with less of the bell's clang.
- **Bath**, a Try button at the top of Levels, sets a slow, soft place to start from: the Thump on every beat, no snare, the shaker far back, sine tones on the root, the fifth and the third, the stab as a bowl struck once in two bars, a low bass line, nothing through the amplifier, the room on. Where there is room it is made as a new scene. It also slows the whole page to about 56 kicks a minute, because the tempo is not part of a scene.
- **The first bass line** is two bars long: the low note every half bar, and once in two bars a step up to the fifth and back.
- **Ring**, in the Fuzz window, is how long the guitar strings ring after each pick before the hand stops them. At the top they ring on, as they always did. Below it a string rings as before for a while (0.03 s at the bottom of the slider, 0.3 s in the middle, 3 s just under the top) and is then stopped, fading in about a twentieth of a second: a clipped chop at the bottom, which is what a skank wants. It is kept in the scene, and a Try button sets it back to the top.
- **No hiss.** The hiss of the earlier pages is not on this page.
- **Which copy.** The Levels window ends with the time this copy of the page was built, so an old copy can be told from a new one.
- **The drums are Drift ring's, with a snare.** The kick is tuned to the base and is one of two (Beat window): the Knock, short, round and dry, or the Thump of the first pages, a long soft low sine. Either plays the kick row of the figure, or every beat with Floor, so the steady Thump of the other pages is Thump with Floor on. The skin and the wood are a few decaying partials each, tuned to the lowest and the highest tone on the square. The fourth row is a snare: a small drum tuned an octave over the skin, two partials with a fall in pitch at the front, and wires, which are noise in a wide band about 3.4 kHz that rattles with the head. The Kit window can give that row Drift ring's snap instead. The shaker is filtered noise. Grit puts the drums and the bass through an old sampler's coarser clock.
- **With a kit cut from a loop, the kick can stay tuned** (Kit window): Tuned, which is the default, is the Knock or the Thump; Loop's is the kick cut from the loop; Both plays the two together. The fourth row can be the loop's hits, the snare or the snap.
- **A kit cut from a loop** (Kit window). Load a loop and the page finds every hit in it: the places where its loudness jumps, in the whole sound or above 2 kHz, so a hat in the tail of a kick is found too. Each hit is measured for how loud, how low and how bright it is, and each of the five drums is dealt a pool of one to three that suit it: the kick the lowest, the skin low ones with some middle in them, the wood quiet ones, the snap loud ones without much low, the shaker the brightest. New kit deals again by chance, the better suited the likelier; Back returns to the kit before. The picture shows the loop with a line at every hit and the kit's hits shaded, one lighting as it is played.
- **Each step keeps its own hit.** An accent takes its row's loudest hit, a ghost its quietest, and a plain hit the one its step counts to. The figure comes round the same, yet its hits are not copies of each other. With Listen up, a plain hit reaches one louder when a lot is going on and one quieter when little is. Draws again takes every hit from its row by chance. Speed plays the hits slower and lower or faster and higher; Length cuts them short. The file is read on the device, kept in that browser, and never sent anywhere; no recording is part of this page.
- **Listen** (Beat window) is how much the drummer hears the rest. At nothing it is a sequencer. Turned up, the steps still never change, but the shaker is played harder when the tones swell, when the guitars are up and just after the square is touched, and softer when things thin out. The ghost notes come and go the same way, and the rest lean a little. A touch on the square is answered with a stronger first step of the kick's next cycle.
- **The band.** The stab strikes the tones as one bell-like chord, in a register of its own, on the steps of its row. The guitars strum or pick one string at a time on the steps of the Fuzz row, harder on an accent and softer on a ghost; set to Swells they leave the row aside. The bass is one voice, from 55 Hz up to 220. Bass, in the Beat window, puts the whole line an octave down (its lowest note between 27.5 and 55 Hz, which wants headphones or real speakers) or an octave up; below 60 Hz the note carries more of its overtones so that it can still be made out.
- **Twang, Tremolo, Slap and Sampler** (Guitars window). Four more settings for the guitars, all at nothing unless turned up; the Try button Twang sets them together with a clean amplifier, for the sound of a clean guitar of the early sixties heard off a sampler. Twang is the string itself: the pick goes toward the bridge, the pluck is brighter, and the top of each note fades sooner. Tremolo swells the loudness three times to a kick. Slap is one duller repeat a step later. Sampler puts the guitars through a drum sampler of 1987: twelve bits and 26,040 samples a second with each sample held and nothing to smooth the steps, its clock falling to 12,000 a second at the far end of the slider, as when a record was sampled fast and played back slow, and after it a filter that opens with each note and closes as it fades.
- **Echo.** The stab and the guitars repeat 2, 3, 4 or 6 steps later, each repeat duller and quieter. It follows the tempo.
- The square, the tones, the note sets with Change, the guitars with their icon on the square, the origin, the head and recording are as on Drift bliss strike.

It installs to a home screen the same way, from `/drift-monotonous/`.

## Drift drifter

Drift monotonous with two things cut out and its drums and bass on six faders, in `drift-drifter/`. Drift monotonous itself is left as it is.

- **What is here:** the tones on the square, the drums on five faders, the bass line, scenes and the Form window, the room, recording, and the amplifier.
- **The drums** are five Euclidean rhythms, one each for the kick, the skin, the shaker, the wood and the snare. A Euclidean rhythm is so many hits spread as evenly as its steps allow. All five play all the time, four steps to a kick, and each stays where it is put. The nest of rings, with Eject and Pull, was tried on this page and is gone; Drift ring still has it.
- **The faders** are under the square, side by side, one for each drum. A fader is its drum's hits: up for more, right down for none. Several fingers can hold several faders at once. Under each is its count, as in `5 of 12`. A touch on a drum's name strikes it.
- **Steps and Turn** are two strips under the faders. They belong to the drum touched last, whose name is inked in. Steps is that drum's number of steps, the denominator, from 2 to 32. Every drum has its own, so a drum of 12 or 7 slides against the ones of 16 and they come round together only after several bars. Turn is the drum's rhythm drawn out, tall for the accent, with the step being played outlined; dragging it sideways turns the rhythm round. `4 of 16` on the kick is four on the floor, and `2 of 16` on the snare, turned 4, is two and four.
- The scenes and the Drums and Bass buttons sit between the square and the faders, and the whole page fits a phone's screen without scrolling: the square gives up some height for it, and on a short screen the faders do too.
- **The kit** is one of two, chosen in the Kit window. **808** is a selection of 25 sounds of the TR-808, recorded from the machine: bass drums on the kick, congas and toms on the skin, claves, rim shot and cowbell on the wood, snares and the hand clap on the snare, hats and maracas on the shaker. They are from the Roland TR-808 Rhythm Composer Sound Sample Set 1.0.0 (1994) by Michael Fischer (Technopolis), whose own text calls the samples absolutely free and states no terms. They are his original samples (16 bit, 44.1 kHz), each cut where it has died away, and they sit inside `drift-drifter/index.html`. They are the only recordings in this repository. **Loop** cuts a kit out of a loop you load: every hit found goes to the one drum it suits best, up to eight a drum. The page's own made-up skin, wood and shaker are no longer offered here; the tuned kick (Thump or Knock) and the made-up Snare and Snap still are.
- **Each hit takes the next sound.** In turn, each hit a drum plays is the next of its sounds, going round, so a fader with four hits and a drum with three sounds come round together every three laps. By chance draws each hit's sound from the drum's own. New kit draws another kit: from the 808, one to four sounds a drum; from a loop, half or more of each drum's hits in a new order. A touch on a drum's name, over its fader, goes through its sounds.
- An 808 bass drum chosen as the kick is played at the tuned kick's pitch, or the octave of it nearest its own 50 Hz. With Both, it is turned over where it would otherwise take from the tuned kick.
- Swing, Listen and Grit are as on Drift monotonous. Fills before a change of scene still play, in the faders' place. Scenes keep the faders. The statistical figure and its New button are not on this page; Drift drifted has them.
- **What is gone:** the stab, and the Fuzz row's own voice (the strings and the catch bar), with the echo that repeated them. They restated the tones' own notes in the tones' own register, so they could thicken the drone and not add to it.
- **The windows for the tones** are two. Tuning has which notes the columns hold, the change between two sets of notes, and the temperament (just, or the piano's twelve equal steps). Timbre has everything about how a tone sounds, from top to bottom in the order the sound is made: the waveform, FM (Colour and Wobble), the swells (depth, Wander, and when they are put back on the kick), the amplifier, and each tone's own volume.
- **The amplifier** is for the tones only: Off or On in the Timbre window, with Gain, Blur, Glide and Tone. It starts off. It has no level of its own: Tones, in the Levels window, is how loud the tones are, through the amplifier or not, and the amplifier is set so that the two are about equally loud (measured with three tones: from 2 dB over to 1 dB under, from no Gain to full). On puts the tones through it in place of the plain tones. There is no guitar on the square: the amplifier has no place of its own. The tones reach it already placed, the left ear's share into one amplifier and the right ear's into the other, and each goes out on its own side. An amplifier driven hard presses everything to the same loudness, which would wipe out the side a tone is on and how far off it is, so both are put back after it: each side is turned to the loudness the tones have at that ear. A tone to the left of the head is fuzzed on the left, as much to the left as the plain tone is; with Space off every tone is in the middle, and so is the amplifier.
- **Snare**, in the Levels window, at nothing is silence. (Before, nothing was read as "no level given" and the snare came back at the other drums' level.) Bath leaves the snare's fader at no hits but turned to two and four, so raising it there does not put the snare under the kick.
- **The bass is the sixth fader**, and plays by rule. Its fader says when it strikes, as a Euclidean rhythm like the drums'. Its notes are a short cycle taken in turn, stroke by stroke: mostly its lowest note, with a step up to the next note the square holds. And every so many strokes one is left out. The three are different lengths (as the page opens: four strokes a bar, a cycle of seven notes, every fifth stroke left out), so a line made of very little takes many bars to come round: that one takes thirty-five strokes, nearly nine bars. With the bass chosen, the Turn strip shows this lap of it, each stroke as tall as its note is high and a left-out stroke as an empty box; New draws another cycle and Back returns to the one before. The notes are the square's own, so the bass is in tune with the tones in either temperament. **Its notes**, in the Beat window, is how long a bass note rings: Plucked, Rung, or Held (until the next note, and at most a couple of seconds past the last), which is how it starts. The old row of steps for the bass, its pads, and the entry by frets are not on this page any more.
- **A first visit starts from Drift monotonous as it was left**: its figure, tones, scenes and loop. A scene or a save that had strings going into the amplifier comes over with the amplifier off; one that had the tones going through it keeps it on. A save from the copy that had the rings opens with the faders as they start.

It installs to a home screen the same way, from `/drift-drifter/`.

## Drift henke

Drift drifter with every drum and the bass put through a sample cell of its own, in `drift-henke/`. Drift drifter is left as it is.

- **The cell** follows the published description of [MicroDrum](https://www.roberthenke.com/technology/microdrum.html), Robert Henke's Max for Live device. It is written from that description alone. None of MicroDrum's code or sounds is in this repository, and he had no part in this page.
- **The faders hold more than hits.** Seven buttons over them say what they hold: Hits, Level, Tune, Decay, Damp, Down and Cut. Fill, after them, throws a fill. Several fingers can hold several faders in any of them.
  - Tune is the speed of the drum's clock, two octaves either way, in ratios of whole numbers up to 6, or in semitones when the tones are on the piano's steps.
  - Decay shortens the sound. Damp fades what is above 500 Hz sooner than the rest.
  - Down keeps one value in two, three and so on up to sixteen, for a coarser clock. Cut is a low-pass of 24 dB an octave.
- **8 bit and 12 bit**, one or the other for each drum. The 8 bits are companded, as old drum machines had them (a sign, three bits of exponent, four of step), so the error falls with the sound and is nothing when the sound is nothing. Measured as the page opens: 35 to 45 dB under each drum, and 48 to 72 dB under it above 5 kHz. The bass opens at 12 bits.
- **Free** never starts a sound from its beginning. The sound goes round without stopping and each hit opens it wherever it is, so no two hits are quite alike. The shaker opens with it on.
- **Sine** puts a sine in place of a drum's sound, through the same cell. Its pitches are the square's own notes, taken in turn, in the drum's register.
- **Start** leaves off the front of a sound, **Scatter** throws each hit left or right by chance, and **Accent** is how far the other hits lie under the first of a drum's lap.
- **Files** is a third kit beside 808 and Loop: several sounds, or a zip with sounds in it. MicroDrum.zip can be loaded as it is downloaded from Henke's page. The files are read on the device and kept in its browser, never sent anywhere. Each goes to a drum by its name, or by how it sounds. In the picture, a touch plays a sound and a second touch gives it to the next drum. The reader was tested with a zip made for the purpose (WAV at 8 and 16 bits, AIFF), not yet with MicroDrum's own.
- **The bass's level** is in the Levels window as well as on its fader. The kick's and the snare's are on their faders.
- **A loop's speed.** With Loop chosen, Speed in the Kit window plays every sound cut from the loop at a quarter of its speed up to four times, pitch and all. The middle of the slider is the loop as it is. Each drum's Tune is on top of it.
- **A loop's hits are brought most of the way level within each drum**: one that was 12 dB under its drum's loudest plays 3 dB under it. Before 30 Dec 2026 each kept the level it had in the loop, so a drum given soft hits and full ones played some of its hits much quieter than others.
- **Fills** are the first thing in the Beat window. Throw a fill, there, and Fill, over the faders, are the same: a fill lands on the first bar line it has room to reach, and a touch while it waits calls it off. Fills also come every so many bars, or before a change of scene.
  - A fill adds to the rhythm and takes nothing out of it. Each drum adds, goes on, or rests. One that adds keeps its own rhythm, and the fill's hits are put in around it; where one would land on a hit of the drum's own, the drum's own is the one struck. One that goes on plays its own rhythm and nothing more. One that rests is silent, so with some at rest a fill has a gap in it. To begin with the skin, the shaker, the wood and the snare add, and the kick and the bass go on.
  - The fill's hits are dealt round the drums that add, a hand of two to four steps to each in turn, in an order drawn for that fill, so every drum that adds gets its share. Until 30 Dec 2026 a drum kept the hits the stock runs gave it, and the runs are nearly all the snare's: counted over 2,000 two-beat fills, the snare had new hits in every one, the skin in 59%, the wood in 21%, and the shaker (which then only went on) in none. Now each of the four has them in 77 to 96%. A save whose parts were still as they then began comes back with the shaker adding; parts set by hand are kept.
  - The first beat after a fill is the landing: what the drums play there, they play as an accent.
  - A fill is 1, 2, 3, 4, 6 or 8 beats long. Busy thins it out or fills it in. The last one keeps the fill last drawn. Each scene has its own fill settings. A drum's part can be changed while a fill waits or plays, and it counts from the next step.
  - Until 30 Dec 2026 a drum that played in a fill played it in place of its own rhythm, and the shaker rested. A save from then, with the parts as they then began, comes back with the shaker going on.
- **Gravity** on a fill is a slider, off to begin with, and one of three things to pull on. In each, the times shrink by the same ratio up to the bar line, and nothing is cut.
  - Hits: the rhythm stays on the grid and the fill's hits come off it, every hit struck afresh. They are far apart at first, each gap shorter than the last by the same ratio and each hit louder (from 0.65 of its level up to all of it), crowding onto the first beat of the next bar. One that would land within 30 ms of a hit of its drum's own is left out.
  - Echo: the fill's hits go into a delay as well, three steps long at first and shrinking exponentially, so the echoes crowd together and climb.
  - Tones: the drone sinks and comes back, sooner each time, and is whole again on the line.
  - The first gravity, which cut the front of the fill into shorter and shorter pieces as Drift bliss strike does a break, is gone: it failed the ear test.
- **A sequenced bass**, beside the bass by rule (Beat window, Bass line). It is a tight loop of sixteenths on two or three notes, drawn by rules and not written out: a cell of three, four, six or eight steps that starts again with the bar; the root, leaps to its octave, in some lines the fifth or a near neighbour, always the square's own; accents between the beats; one or two notes a bar that slide into the next. The bass's fader is how many of the steps are struck, and the beats, where the kick is, are the last to be filled. Steps is the loop's length and Turn slides it against the drums. New draws another and Back returns. Push: every so many bars the second half of the bar comes a sixteenth early. This is the line the page opens on.
- **A dub line** for the bass, another choice beside the sequence: a few long low notes over two bars, with silence between them, no octaves, and nothing begun on the third beat, where a half-time snare is. Each note has a wobble of its own, 2, 3, 4 or 6 a beat, or one for the whole of a short note. The bass's fader is how many notes there are. Its strip draws each note as long as it is, with its wobbles in it.
- **Wobble**, a second sound for the bass (Kit window, Bass), in two voices with no saw, no square and no resonant filter. Sub is a sine driven harder and softer into a soft clip. Growl is frequency modulation, pushed in and out, over a plain sine. It opens on one wobble for each note, shut at both ends, so the rhythm heard is the line's own; an accent opens further, and tied notes share one. It can also go at 1, 2, 3, 4 or 6 a beat, or change by the half bar. Notes, plucked, leaves the steps that are not struck silent. It goes straight out, with no room and no echo. It took the place of two others, a plucked resonant one and a slow filter wah, which both failed the ear test as rave.
- **Log**, a third voice beside Sub and Growl (1 Jan 2027; on Drift henke, Drift path, Drift euclid, Drift euclid yoked and Drift sample): a log drum, struck and not wobbled. Each note starts above its pitch, an octave for an accent and a fourth for the rest, and is down on it within a thirtieth of a second. It is frequency modulation by a second sine 11/16 as fast, pushed hardest at the strike, so a knock of close, uneven overtones falls inward onto a round low note. A light soft clip gives the low note its octave and twelfth. With it the Wobble slider reads Wood and says how much knock, Notes says how long a note rings before the next one ends it (to a tenth of its level in about 0.3, 0.8 or 2.4 seconds), a note tied to the next slides into it without being struck, and Wobbles a beat and the wobble's ring are put away. The line's rules are not changed, and Sub and Growl are as they were (the engine's output with them is the same sample for sample). Measured, not heard: in a note at 55 Hz with Wood at 75%, two thirds of the first 30 ms is between 150 and 400 Hz and nothing is above 1 kHz; after a quarter of a second 97% is below 70 Hz.
- **Motor** and **Dub**, beside Bath in the Levels window, set a bass and a kit to go with it and leave the tones and the tempo as they are. Motor is the sequence over a kick on the beats, a shaker between them and a snare on two and four. Dub is the dub line in half time: the kick on the one, the snare on the third beat, a few hats. Each is made as a new scene where there is room.
- **The amplifier** is not Drift drifter's fuzz. It has three kinds, and all of them bend each tone by itself, before the tones are added together. A curve put on a whole chord gives sums and differences of its notes, which belong to no tone; put on one tone it gives only that tone's overtones. The curve is driven by the tone's own swell, so the swells are left whole. Bloom grows the overtones above a tone, each the same fraction of the one below, and they rise and sink with its swell. Halo leaves the tones as they are and hangs their octaves, twelfths and second octaves over them in a long tail. Rotary is a gentler Bloom through a slowly turning speaker, which bends every tone by the same share, so the ratios hold. Gain, Blur (the tail), Glide and Tone work on all three. Measured with three tones: the fuzz put about a tenth of the sound on no tone and left 0.4 dB of a 13 dB swell; these put none there and leave 8 dB as they open, all of it with no Blur. A save made with the fuzz opens on Bloom.
- **What the kick and the bass sound like** is in the Kit window, under One drum: the kick's Thump or Knock and its octave, the bass's pitch and how long its notes ring. The Beat window is the fills, the tempo and the drummer.
- **Reset** puts everything back as on a first visit, with no tones on the square. The sound goes on if it was on. Takes and loaded sounds stay. For half a minute the same button is Undo.
- **What went out to make room:** Grit, the kit's Speed and Length, the Kick, Snare and Bass sliders in the Levels window (they are on the faders, under Level), and the line of text over the faders. New and Back, for the bass, are beside the scenes.
- Not here from MicroDrum: Gate, as a rhythm on faders has no note lengths, and playing a sound across a keyboard.
- Scenes keep the cells. A first visit starts from Drift drifter as it was left.

It installs to a home screen the same way, from `/drift-henke/`.

## Drift sample

Drift euclid with a microphone, and with a sound of your own as the tones' wave, in `drift-sample/`. Drift euclid is as it was. A first visit starts from Drift euclid as it was left, or from Drift path. Made 1 Jan 2027.

- **Microphone**, the first thing in the Kit window, listens for up to 30 seconds; touch it again to end. The page goes quiet while it listens, so it does not record itself. What it heard becomes the loop, as if a file had been loaded: Sounds goes to Loop, so the drums are cut from it, and the tones' waveform goes to Sample. Nothing is sent anywhere.
- **Sample**, a sixth waveform in the Timbre window, gives each tone one cycle of the loop, cut where the sound has a pitch and played round and round at the tone's own pitch. The loop can be what the microphone heard or a file loaded with Load a loop. Until there is a loop of your own the tones stay sines.
- **Place**, under the waveforms when Sample is chosen, is where in the sound the first tone's cycle is cut. Each tone cuts its own further on, a seventh of the places for each step of its turn, so a chord is several moments of the sound at once. Place is kept in each scene.
- How a cycle is found: every 25 ms the page asks how well the sound matches itself a little later, at every lag from 1/500 to 1/60 of a second. Where it matches well the sound has a pitch, and the lag is its cycle. Up to four cycles in a row are laid over each other, the step where the end does not meet the start is taken out, and overtones above 8 kHz in the sound as it was are left out, so breath does not become hiss. Every cycle is brought to the same strength. A sound with no pitch anywhere, such as a drum loop, gives its loudest places with a set cycle, and the page says no pitch was found.
- The recording is taken as plain numbers and written as a WAV, so no codec stands between the voice and its cycle. A loop kept on this page is the page's own (`drift-sample-loop`); the other Drift pages share theirs, which this page reads on a first visit and never writes.
- Inside the Claude phone app a page is given no microphone; there the page says so, and a voice memo loaded as a loop does the same.
- Measured, not heard, with made-up voices whose overtones are known. Without a browser: the cycle's length found within 0.03% and the cut cycle's overtones within 0.1% of the strongest for five held vowels; for a rough voice with breath under it, within 2.2% at the middle place and 15% at the worst. In Chrome at phone size, with a made-up voice standing in for the microphone: the recording became the loop and the kit, each tone's oscillator sounded its cycle's overtones within about 1 dB, the page's level was at nothing while it listened, and the voice was there after a reload. Not tried on a phone's own microphone.

## Drift euclid yoked

Drift euclid with rhythm yoked to pitch, in `drift-euclid-yoked/`. For its first half hour the page was called Euclid yoked, in `euclid-yoked/`; a save left there is taken up on a first visit. Drift euclid is as it was. A first visit starts from Drift euclid as it was left, or from Drift path. Made 31 Dec 2026.

- **Each tone's ring is its pitch ratio.** Of the ratio's two numbers the larger is the steps and the smaller is how many of them swell, spread as evenly as they will go. A tone at 3/2 swells on 2 of every 3 steps, one at 5/4 on 4 of every 5, one at 8/3 on 3 of every 8, and one at 1/1 on every step, which is the plain swell. Left of the origin the ratios are upside down and the rings are the same.
- There is nothing to set: no ring sliders for the tones. Move a tone to another column, by hand, along a path, by a change of notes or because the origin travels, and its rhythm changes with its pitch. The list of tones says each one's ring.
- A tone's row says how fast the steps come, as on Drift euclid, and Swell depth says how far down a tone stays on a step that does not swell.
- Each hit is a swell or a strike, with the same four sliders as on Drift euclid. Here the small drawing shows one hit and three steps left out, since there is no one ring to show.
- Each tone's ring is also turned a different number of steps round, 1 for the first tone, 2 for the next and so on, so two tones at the same ratio do not swell on the same steps. The list of tones says each one's turn.
- The bass's wobble keeps its own ring and its two sliders, as on Drift euclid.
- Measured in Chrome, read off each tone's own level at Swell depth 75%: 3/2 stands at 1.00 1.00 0.25, 4/3 at 1.00 1.00 1.00 0.25, and the same tone dragged to 5/6 at 1.00 1.00 1.00 1.00 1.00 0.25.

## Drift euclid

Drift path with a Euclidean ring on the tones' swells and on the bass's wobble, in `drift-euclid/`. Drift path is as it was. A first visit starts from Drift path as it was left. Made 31 Dec 2026.

- **The swells' ring** (Timbre window: Swells, Steps). Until now a tone's loudness rose and fell as a plain cosine. Here the swells have a ring, as each drum has: of every so many steps, so many swell, spread as evenly as they will go by the drums' own rule, and on the rest the tone stays down at the floor Swell depth sets. A swell that is there has the shape it always had and reaches its top exactly on its step.
- A tone's row says how fast the steps come: the row for 2 swells a beat gives 2 steps a beat, so a ring of 8 steps turns once in 4 beats there and once in 32 beats on the row for 1 in 4 beats. Every tone turns the same ring, each at its own row's speed. Each tone's ring is turned a different number of steps round: 1 for the first tone, 2 for the next and so on, so the tones do not all swell on the same steps. Nothing sets the number; a tone keeps its own when another is taken away, and the list of tones says it. With as many swells as steps it is the plain swell again.
- The steps are counted from beat 0 and carry on through each putting back of the swells on the kick. Rows below the origin run half a step late, as their swells always did. Each scene keeps its own ring. A page begins with 3 of 8.
- **Each hit is a swell or a strike** (Timbre window: Each hit is, on this page and on Drift euclid yoked; added 1 Jan 2027). Swells is the shape above, and a page keeps it until Strikes is chosen. A strike is struck on its step and shaped by four sliders: Attack is how long the tone takes to reach its top; Decay is how long it takes to fall from there to the Sustain level, where it stays until the step ends; Release is how long it then takes to fall away. The times are in steps (attack 0.02 to 1, decay 0.1 to 4, release 0.05 to 4), so every row plays the same shape at its own speed. A hit on the very next step strikes again from wherever the tone then is. Sustain at nothing is a strike that dies away; Sustain full with a short Release is a gate. A small drawing under the choice shows the ring in the shape as set. Each scene keeps its shape. He asked for this after seeing the swells drawn: what he had in mind was "stuff like struck on each hit, but maybe with attack decay release sustain controls".
- How a strike is made: the ring's turn is worked out point by point, 4096 points to the turn, and a Fourier transform gives the oscillator its 2047 terms. Measured in Chrome off a tone's own level, by quarters of a step, a ring of 3 of 8 with the strike as a page gives it reads 0.93 0.73 0.58 0.48 on a hit step and falls on through the steps left out to 0.27; as a gate it reads 1.00 through the hit step and 0.25 after.
- **The wobble's ring** (Kit window with the bass chosen: Open, Steps). Of every so many wobbles, so many open, and on the rest the bass stays shut, a plain low note. When the wobble goes by the beat the ring is counted from beat 0; with Each note, and on the dub line, it is counted in wobbles as they come. A page begins with 5 of 8.
- Swelling, the wobble speed taken from the swells, is not on this page: by ear it failed in every form on Drift path. A save that had it comes back as Mixed.
- How it is made: one oscillator plays a whole turn of the ring, as a waveform built from the ring's Fourier series, so it stays locked to the clock as the plain swell was. Measured in Chrome, read off each tone's own level: on a ring of 3 of 8 the steps stand at 1.00 0.25 1.00 0.25 0.25 1.00 0.25 0.25 with Swell depth at 75%.

## Drift path

Drift henke with tones that walk and a bass that listens to them, in `drift-path/`. Drift henke is as it was. A first visit starts from Drift henke as it was left.

- **Tones that walk.** In the Paths window (the Origin window of the pages before, with the origin's own path below), choose My path under Tones and drag a tone: the crossings you pass become its path, drawn as a dotted line, and the tone walks it there and back for as long as it sounds, at the pace you drew it.
  - It steps. On a sixteenth it is put on the crossing the path has reached, as a finger would put it: its pitch goes from one note of the set to the next, and its swell from one row's rate to the next. Only the last 30 ms glide.
  - A slider gives the next path drawn its length, from 1 beat to 32 there and back. Whole beats are the wide stops; up to 8 beats there are quarter beats between them, and up to 16, halves. Each tone keeps the length it was drawn with, and every path is counted from the same beat. So a path of 3 beats meets the bar every 12 beats, and one of 4¼ beats (17 sixteenths) comes round a sixteenth later each time. Until 30 Dec 2026 the lengths were seven chips, 4 to 32 beats; paths saved with those keep them.
  - A scene's paths keep one count of beats, and the count stops while another scene plays. So when a scene comes back, by hand, by the form or by Roam, each of its paths carries on from where it left off, and a path longer than its scene's turn is heard through, a turn at a time. A change on a line takes the path up at the very next sixteenth. The counts are kept only while the page is open: after a reload every scene's paths start from their beginnings. Before 30 Dec 2026 a path kept counting while its scene was away, so with a pad of 4 bars, two scenes in the form and a path of 32 beats, the scene came back at the path's start every time and its way back was never heard.
  - A touch on empty ground and a drag makes a new tone that walks. With Still chosen, dragging a walking tone takes its path away. Stop them all leaves every tone where it is. A tap takes a tone away, as ever.
  - Paths are crossings of the grid, so they keep their shape when the note set or the origin changes, and play other notes. They are kept in the save and in each scene.
- **The wobble's speed, taken from the swells.** Swelling is a new choice among the bass wobble's rates in the Kit window, and the one this page begins on. The tones' swells set how fast the bass wobbles: 1 a beat when every tone's swell is down, 6 a beat when every one is up, and between as they rise and fall (6 to the power of how far up they are, taken together). So the wobble hurries and slackens with the tones.
  - The swells are Added or Multiplied, a choice that shows with Swelling. Added: the speed follows how far up the swells are on average, and it moves at the swells' own rates. Multiplied: the swells are multiplied together, so the wobble is fast only when they are all up at once and slow the rest of the time, and the differences between the swells' rates come into its rhythm. One tone alone gives the same either way.
  - A steady tone counts as always up, so with every tone steady the wobble runs 6 a beat. With no tone sounding it goes as Mixed does.
  - The wobble starts afresh whenever the swells are put back on the kick. Wander is followed: the page sends the engine each swell's clock when it changes.
  - Notes last as they do at any numbered rate: plucked, rung or held.
  - The first version, on the morning of 30 Dec 2026, took the wobble's depth from the differences between the swells' rates. It was refused by ear ("swells sounds lame") and is gone.
- Adding `?probe` to the address gives the tests a look at the tones and the clock from outside. It changes nothing that sounds.

## Drift drifted

Drift drifter as it was before its drums went back onto rings, in `drift-drifted/`. Drift drifter itself has since gone from rings to faders.

- The drums are the figure again: five lanes (kick, skin, wood, snare, shaker), each a row of steps that goes round at its own length, written by New from the usual odds of a drum kit or by hand as pads, with Floor, Back, and the Beat window's kinds of figure and Stray.
- Everything else is Drift drifter's: the tones, the bass line under Bass, scenes and the Form window, the kit, the room, recording, and the amplifier, which takes the tones only, has no guitar on the square and is heard from where each tone's circle is. No stab, no Fuzz row voice, no echo.
- A first visit starts from Drift drifter as it was left, so the figure and the scenes made there before the rings came back are here; failing that, from Drift monotonous.

It installs to a home screen the same way, from `/drift-drifted/`.
