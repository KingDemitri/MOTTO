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
