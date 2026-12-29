# Capture notes, Dec 29 2026 (screenshots)
Harrison MPC Spectral Compressor ("Post"): Freq Range Full / High / High Mid / Mid / Low Mid / Low; Knee (default 15.0); Trim (0.0 dB);
6 bands 16-50, 50-200, 200-500, 500-2k, 2-8k, 8-20k Hz, each a slider reading -6.0 dB by default. Same engine as Bass Flow's compressor,
full range.
Harrison Multi Band Compressor ("AVA"): 4 bands split at 100 Hz, 500 Hz, 5 kHz; per band In, Solo, a slider (0 dB default, +-15 scale);
global Expand switch, Attack 5.0 ms, Release 20 ms, Knee 12.0, Makeup 0 dB; RTA, Decay, Length, "Lightning" and "Sum" menus,
Sidechain (Ext Key, EQ), Auto Solo.
SSL Digicrush v1.1.4: Overload 0-100%, Downsample 200 Hz..OFF, Jitter 0-100%, Bits 1-24, Bit Mode Destroy / Smooth / Gate / Noisy,
Anti Aliasing on/off + Freq -100..+100%, Anti Images on/off + Freq -100..+100%, Mix 0-100%, Output -24..+24 dB.
Later if time: Slate FG-73, FG-76, Hollywood, London, New York (preamps), FG-116 Vintage, FG-Dynamics, SD-3A (compressors).
Not installed: Gate:Classic, Gate:Drums, Transient Shaper, Harrison DeNoiser.
- The user owns oeksound soothe2 (not part of the Slate subscription): study any time after Jan 3, for the tone shaper / resonance taming and MOTTO spectral ideas.
MPC renders P1-P3 (Dec 29): almost untouched. P1 within 0.0003 of the input; P2 / P3 differ only on the loudest moments
(100 Hz staircase near 0 dBFS, top of the 0 dBFS sweep), by -58 dB at most (P3). Every level/sweep/pink/loop measure is unchanged.
-> its threshold sits near 0 dBFS and the band sliders set depth only (Bass Flow's version had Sensitivity to lower it). Trim
probably drives the detector: re-render with Trim at max (P4).
P4 (P2 + Trim max): Trim = a plain +10.0 dB gain (max +10 dB). Still no compression anywhere: every tone, sweep, pink-noise level
and the drum loop is exactly the input +10 dB, even with peaks above 0 dBFS. With these controls the MPC does not compress the
test signal; whatever sets its sensitivity isn't on the main panel (gear menu?). Low priority: Bass Flow's version of the engine
is already measured.
P5 (left handle = threshold, at its minimum -60; sliders -24, knee 1, trim 0). MPC finally acts:
- Below about -60 dBFS nothing; by -50 a tone is cut ~21 dB and from -40 up it is cut by a FIXED ~23.3 dB at 100 Hz and 1 kHz
  (-18.3 at 8 kHz): the sliders set a maximum cut ("depth"), not a ratio. Above threshold + knee the band simply sits at -depth,
  so it behaves like a dynamic EQ / ducker, not a ratio compressor.
- Cut vs frequency (sweeps, same at -40/-12/0 dBFS): 20 Hz -11, 40 -21, 60-1k -22.5..-23.5, 2k -22.9, 4k -21.6, 8k -18.2, 15k -11.3.
- Timing: cut applies within the first 5 ms (1 kHz, 8 kHz); at 100 Hz the gain ripples +-5 dB for ~50 ms (detector follows the
  waveform). On a level drop it lets ~15 dB back for ~30 ms then returns to full cut (release about 30-40 ms).
- Drum loop: RMS -17.6 dB, crest 16.0 -> 23.3 dB (body cut, transient edges pass). 1-sample latency.
MPC study done.
Multi Band Compressor C1-C7 (Dec 29): no gain change in any render (every tone, sweep and the drum loop exactly 0.0 dB), although the
signal path is active (3rd-harmonic floor changes from about -150 to -198 dB: crossover processing). Even with master threshold
about -30 and band 2 at -20 (C3) or +20 (C4), Expand on, knee min, attack 0.2 ms / release 200 ms. Something else gates the
compression (Lightning / Sum menus?). Not resolved; low priority.
C8 (master threshold -30, every band depth at its deepest = -12 dB) / C9 (C8 + band 2 slider -20):
- Same "depth" engine as MPC: above threshold + knee each band is cut by a fixed amount = depth (here -12.0 dB at every frequency).
  Knee 12: 1 kHz -3.0 at -24 dBFS, -10.6 at -18, -12.0 from -12 up (100 Hz -2.0 / -7.8 / -12.0; 8 kHz -3.8 / -12.0 / -12.0).
- The band slider is a per-band THRESHOLD OFFSET: band 2 (100-500 Hz) at -20 starts cutting 20 dB earlier (quiet -40 dBFS sweep:
  200-500 Hz -8 dB, 100 Hz -3.5 at the crossover, other bands untouched).
- Timing (attack 5 ms, release 20 ms defaults): full cut within about 15-20 ms (5 ms frames -1 -7 -10 -11 -12), recovers within ~40 ms.
- Drum loop: RMS -6.4 dB, crest 16.0 -> 21.3 (C9 -8.7 / 22.6).
Multi Band study done.
Digicrush D1-D5 (MOTTO test signal; noise+distortion on the 1 kHz staircase, dB re the tone, at -60/-48/-36/-24/-12/0 dBFS):
- D1 default: bit-transparent (max difference 0).
- 8 bits, all modes: about -45 to -50 dB at 0 dBFS, rising ~12 dB per 12 dB quieter (fixed noise floor of 8-bit quantisation).
- Destroy: -6 -6 -13 -24 -38 -49; silence becomes -48 dBFS noise; a -60 dBFS tone reads +13.9 dB (it lands on the steps).
- Smooth: +10 +2 -12 -25 -35 -47; silence stays silent (no idle noise).
- Gate: mutes below about -50 dBFS (-60 tone gone, -48 at -6.2 dB), silence silent; -15 -29 -39 -50 above.
- Noisy: +14 +3 -9 -21 -33 -45; silence becomes -48 dBFS noise (dithered).
Digicrush D6-D10:
- Downsample is sample-and-hold with no smoothing by default: a 1 kHz tone at 8 kHz rate gives images at 7k / 9k (-17 / -19 dB),
  15k / 17k (-22 / -23), 23k (-24): the zero-order-hold sinc roll-off. An 8 kHz input folds to DC (removed).
- Anti Aliasing on (D7): the input is low-passed before decimation; images unchanged (they come from the hold).
- Anti Images on (D8): a reconstruction filter after: images drop to -48 (7k) / -66 (9k) dB, the rest gone.
- Jitter 100% (D9): random timing error added: noise sidebands near the tone (strongest -28 dB) and an 8 kHz tone smeared into noise.
- Overload 100% (D10, no downsample): hard clipping into a near-square: odd harmonics 3k -10, 5k -14, 7k -18, 9k -20 dB (a square is
  -9.5 / -14 / -17 / -19); output pulled way down (drum loop peak -28 dBFS, RMS -9 dB): heavy clip with automatic level drop.
Digicrush study done.
