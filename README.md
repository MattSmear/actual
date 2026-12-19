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

## Drift + drums

A steady kick with tones that swell in ratio with it, in `drift-drums/`.

- The beat is the base pitch divided down by 64, 128 or 256. At a base of 220 Hz and 128, that is 103 beats a minute.
- The kick is a sine a chosen number of octaves below the base. It runs on oscillators alone, with no timers.
- On the square, across is pitch ratio and up is swells per beat: steady, 1/4, 1/2, 1, 3/2, 2, 3, 4. Each swell peaks on the kick.
- Wander lets each tone's swell run a little fast or slow, so it slides against the kick. A phase reset puts the swells back every 4, 8, 16 or 32 beats, or never.
- FM comes as colour (a multiple of the tone's pitch) and wobble (a ratio of the beat). Reverb and hiss have their own switches.
- The listener, volume per tone and recording work as in Drift field. The head makes one trip every 4, 8, 16 or 32 beats.

It installs to a home screen the same way, from `/drift-drums/`.

### Putting it on a phone

The page has to be served from a web address. GitHub Pages does that from this repository if the repository is public, or if the account has GitHub Pro. A Pages site is public on the internet even when its repository is private.

1. Settings, Pages, deploy from branch `main`, folder `/ (root)`.
2. Open `https://<account>.github.io/actual/drift-field/` on the phone.
3. Add it to the home screen from the browser's share menu.

### Earlier versions

`drift-field/earlier/` keeps two candidates that came before the pad.

- `first-field.html`: voices that sample a pool of ratios by themselves, with hold and let go.
- `sliders.html`: a few tones, each with pitch, fine, volume and wander sliders.
