# How the pages are made

The pages in this repository are built by scripts, and until 28 Dec 2026 those scripts lived only in the workspace of one chat. This folder is a copy of them, so that the work can go on from a fresh workspace.

## What is here

- `scripts/`: the builders (`mk_*.py`), the sound engines they put into the pages (`*.js`), and a few tests (`*.mjs`).
- `base/drift-bliss-strike.html`: the one page the current chain starts from, as it is made for a Claude artifact (no service worker, no manifest link).

## The chain for the four newest pages

1. `mk_monotonous.py` reads `drift-bliss-strike/index.html`, changes it by exact text replacements, and puts in `mono.js` (the drum, bass and kit engine, class `Rings`), `catchlib.js` and `sp12.js`. It writes `drift-monotonous/index.html`.
2. `mk_drifter.py` reads that built page, changes it the same way, and puts in `k808.js`. It writes `drift-drifter/index.html`.
3. `mk_drifted.py` reads the same built page and writes `drift-drifted/index.html`.
4. `mk_henke.py` reads the built page of Drift drifter, puts `cell.js`, `gravity.js` and `wob.js` into the engine's class and `henke.js`, `fills.js`, `bass.js` and `bliss.js` (the amplifier; tested by `abrowser.mjs`) into the page, and writes `drift-henke/index.html`.
5. `mk_path.py` reads the built page of Drift henke, puts `couple.js` into the engine's class (the wobble's speed taken from the tones' swells) and `paths.js` into the page (tones that walk a drawn path, and the swell clocks sent to the engine), and writes `drift-path/index.html`. Its tests: `ecouple.mjs` (the engine alone), `pbrowser.mjs` (walking tones in Chrome), `pcouple.mjs` (the coupling end to end, and the Bass slider in Levels), `pmul.mjs` (the swells added or multiplied) and `pfirst.mjs` (a first visit from Drift henke's save). The page tests open the page with `?probe` in the address, which gives them a look at the tones from outside. A page's site folder also needs `sw.js`, `manifest.webmanifest` and the three icons, copied from the page before and renamed by hand: `mk_site.py` writes only `index.html`.
6. `mk_euclid.py` reads the built page of Drift path, puts `adsr.js` (a hit's shape: the swell, or a strike with attack, decay, sustain and release, its turn by a Fourier transform, its sliders and its small drawing; shared with Drift euclid yoked) and `euclid.js` into the page (the rings of the swells and of the wobble: the pattern, the ring's turn as a sum of cosines and sines for the oscillator that plays it, the sliders), changes the engine's wobble so a wobble the ring leaves out stays shut, takes the Swelling speed off the page, and writes `drift-euclid/index.html`. Its tests: `eeu.mjs` (no browser: the ring's turn against its definition, and the wobble's ring in the engine) and `peu.mjs` (in Chrome: the ring read off each tone's own level, the sliders, scenes, saves, a first visit after Drift path). Its site arguments are in `euclid_site_args.txt`.
7. `mk_yoked.py` reads the built page of Drift euclid, puts `yoked.js` in place of `euclid.js` (each tone's ring is taken from its own pitch ratio; a ring's turn is worked out once and kept), takes the swells' ring out of the save, the scenes and the Timbre window, has a tone take its new column's ring when it changes column, and writes `drift-euclid-yoked/index.html`. Its test: `pyk.mjs` (in Chrome: each tone's ring read off its own level, a tone dragged to another column, the list of tones, a first visit after Drift euclid). Its site arguments are in `yoked_site_args.txt`. The page began as Euclid yoked in `euclid-yoked/` and was renamed within the hour; its takes are still kept under `euclid-yoked-takes`, and a save under `euclidyoked.v1` is taken up on a first visit.

`mk_site.py <folder> "<short name>" "<description>"`, run from the folder above `scripts/`, copies a built page into the site folder and adds the manifest link, the icons and the service worker.

The older pages have their own builders here (`mk_ring.py`, `mk_fuzz.py` and so on). Their starting pages are not in this folder. Each page's artifact copy is what its builder wrote, and the site copy is that plus the lines `mk_site.py` adds.

## Putting it back in a fresh workspace

Every path in the scripts starts with `/home/claude`.
8. `mk_sample.py` reads the built page of Drift euclid and puts in `smp.js` (the sample as the tones' wave: `smpScan` finds the places in the loop that have a pitch, `smpCycle` cuts one cycle at a place and gives its overtones, and the page's part gives each tone its cycle by Place and by the tone's turn) and `mic.js` (the Microphone button: the sound taken as plain numbers through a sound context of its own, written as a WAV and handed on as the loop; and the Place slider's listeners). It adds the waveform Sample, keeps the loop in the page's own store `drift-sample-loop` (reading the shared `drift-screw-loop` only when its own holds nothing), and writes `drift-sample/index.html`. Its tests: `smpt.mjs` (no browser: the cutter against made-up voices whose overtones are known) and `psm.mjs` (in Chrome with `--use-file-for-fake-audio-capture`: a made-up voice as the microphone, the kit, each tone's cycle and what its oscillator sounds, Place, a reload, another page's loop, the microphone refused). Its site arguments are in `sample_site_args.txt`.

Shorter steps and octaves (2 Jan 2027): the helpers are at the end of `adsr.js` (`SX`, `BX`, `sxIn`, `bxIn`, `ocIn`, `ocUp`, `holdArm`, `holdOff`), since both euclid pages carry that file; the rest is one section of `mk_euclid.py`, before the deal, so Drift euclid yoked and Drift sample have it. `amRate` is the row's rate times `SX`. The wobble's number goes to the engine as `bwob.x` and is read in `wobPos` and `wobRun`. A tone's octave is `d.o`, in `fOf`. The touches are changed in the page's own pointer handlers: a tap calls `ocUp`, a hold (`HOLDMS`) removes. Tests: `ewx.mjs` (the engine), `poct.mjs` (the three pages); `ptu.mjs` now holds a tone to take it away.

The deal (1 Jan 2027): `deal.js`, put into the page by the last section of `mk_euclid.py`. `dlOrd` is the tones in their drawn order, `dlPat` which steps of the cycle are a tone's, `dlFour` and `dlWave` the cycle as the swell oscillator's wave; `d.dq` is the deal a tone's swell is playing, and `lfoF` and the tone's level read the cycle's length and average from it. `dlTick` begins the swells again when the order or the hand changes. Just before that section `mk_euclid.py` keeps the page as it stands and writes it to `scripts/out/drift-euclid-nodeal.html`; `mk_yoked.py` builds from that, so Drift euclid yoked has no deal. `mk_sample.py` builds from the page itself and has it. Tests: `edeal.mjs`, `pdeal.mjs`.

The six fill numbers (1 Jan 2027): `fills.js` holds them in `FL` (`ts`, `hd`, `gh`, `rs`, `rm`, `ld`) and sends the last three with each fill; `gravity.js` and the landing line in `mk_henke.py` read them, and fall back to the old fixed numbers for a fill that names none. The sliders are `FILLMORE` in `mk_henke.py`, put at the end of the Beat window. `efk.mjs` checks the engine and `flMake` against the versions before (`keep/fills-v7.js`), `pfk.mjs` the five pages.

The steady string (2 Jan 2027): in `ToneStr.run`, a string left to ring has a one-pole filter inside its loop (`R`, `hx`, `hy`) in place of the slow follower that let a standing push run away at high pitches; `hg` and `hd` give the note back what that filter takes and how far it moves it; the reading between two samples is weighted to be exact at the note's pitch; `ka` holds the loop's loudest value at 1; and any loop past 16 is emptied (`burst` counts these). `keep/tstr-v3.js` is the string before. `estr.mjs` part 4b runs it at every octave; `soak.mjs <page> <seconds> <octave of the steady tone> <waveform chip>` runs a busy page in Chrome and watches what leaves it.

The string's pitch (1 Jan 2027, evening): the `tonestr` processor has two parameters, `f` (the tone's pitch, set in `tick` beside the oscillator's) and `det` (cents; the tones' wobble is wired to it). `ToneStr.run(e,out,n)` no longer takes the tone's sine. `keep/tstr-v1.js` is the string that measured its pitch. Tests `estr.mjs` (part 5) and `pstr2.mjs`.

The waveform String (1 Jan 2027) is put in by `mk_euclid.py`: `tstr.js` is the string (`ToneStr`, handed to the audio thread with the other classes as the processor `tonestr`), `strIn` wires a tone's oscillator into it and it on to the tone's level, and `lfoStart` sends it the tone's swell. `mk_sample.py` matches the strings `mk_euclid.py` leaves, so a change to the waveform code there has to be matched here. Its tests: `estr.mjs` (no browser) and `pstr.mjs` (Chrome, the three pages).

The bass's log drum voice (1 Jan 2027) is in `wob.js` (`logHit`, `logRun`) and its controls in `bass.js` and `mk_henke.py`, so every page from Drift henke on has it. It is the arithmetic of Paul Kellett's mda DX10 with the numbers of its Log Drum preset; `dx10ref.mjs` is that synthesizer's loop ported line for line, as the yardstick, and `LICENSE-mda.txt` is its licence (MIT; copyright 2008 Paul Kellett, and 2021 to 2025 M.I. Hollemans for the JUCE version it was read in). Its tests: `elog.mjs` (no browser: Sub and Growl the same sample for sample as before; the page's note against `dx10ref.mjs`; the sub in step; ring times; notes that overlap; a tied note's slide; levels) and `plog.mjs` (in Chrome, all five pages: the Log chip, what the engine is sent, what is put away, a reload).

```
git clone https://github.com/MattSmear/actual /home/claude/actual
mkdir -p /home/claude/scripts /home/claude/drift-bliss-strike /home/claude/drift-monotonous /home/claude/drift-drifter /home/claude/drift-drifted /home/claude/drift-henke
cp /home/claude/actual/build/scripts/* /home/claude/scripts/
cp /home/claude/actual/build/base/drift-bliss-strike.html /home/claude/drift-bliss-strike/index.html
cd /home/claude/scripts && python3 mk_monotonous.py && python3 mk_drifter.py && python3 mk_henke.py && python3 mk_path.py && python3 mk_euclid.py && python3 mk_yoked.py && python3 mk_sample.py
```

If the workspace has another home, change the prefix in the scripts in one pass.

After changing a script, copy it back into `build/scripts/` in the same commit as the page it changed. Nothing else keeps this folder true.

## Checking a build

- `python3 -c "import ast;ast.parse(open('mk_drifter.py').read())"` before running a builder. A builder that stops with an error leaves the old page in place, and a pipe into `grep` hides the error: read the builder's last line.
- Take the largest `<script>` out of the built page and run `node --check` on it.
- `e808.mjs` and `ebass.mjs` run the engine with no browser. `ehenke.mjs` does the same for Drift henke, from its built page, and `hbrowser.mjs` drives that page in Chrome. `efill.mjs` and `fbrowser.mjs` are the same two for its fills, gravity and Reset, `eadd.mjs` and `fadd.mjs` for fills that add over the rhythm (`eadd.mjs` wants a copy of the page from before that change at `/home/claude/keep-henke-before-add.html`: commit b08ae7a's `drift-henke/index.html` will do), `espd.mjs` for the loop's Speed in the engine, `ks1.mjs` for its slider, `sn2.mjs` for the levels of a loop kit's hits (with `mkloop2.mjs`, which writes a made-up loop with soft and full snares), and `ebass2.mjs` and `bbrowser.mjs` for its sequenced bass.
- The other tests drive the page in headless Chrome at phone size through Playwright (`rmlib.mjs`, `k8lib.mjs`), from a local server: `cd /home/claude && python3 -m http.server 8790`. They record a take with the page's own Record button and measure it. They were written against one workspace's Chrome and Playwright paths, which are at the top of `rmlib.mjs`.
- Add `?pagethread` to a page's address to run its engines on the page's own thread, which is what a phone falls back to. Test both.

A test can show that hits land on their steps and that levels are what they should be. It cannot show that anything sounds good. Nothing in this repository was heard by the one who wrote it.

## Things that have gone wrong

- An engine is a class handed to an audio worklet as text. Everything it uses has to be inside the class. A mistake there shows as silence, not as an error.
- Replacements are by exact text and are counted. One that matches nothing stops the build, which is what is wanted. Cutting by position instead has destroyed work once.
- The page's drums wait for the bar line when a scene changes. Anything new sent to the engine with the drums has to wait with them (`later` in `mono.js`).
- A browser on the site keeps one saved state for each page under its own key (`driftdrifter.v1` and so on). A new field needs a default for saves that lack it, and scenes inside a save need the same.

## Sounds that are not made by the page

`scripts/k808.js` holds 25 of the 116 sounds of the Roland TR-808 Rhythm Composer Sound Sample Set 1.0.0 (1994) by Michael Fischer (Technopolis): his samples, each cut where it has faded out. `mk808.py` wrote that file from the set as repackaged in the npm package `@fluid-music/tr-808` (0.0.2). The set's own text calls the samples absolutely free and states no terms. No other recording is in this repository. A loop that a page plays is the player's own file, read on their device.
