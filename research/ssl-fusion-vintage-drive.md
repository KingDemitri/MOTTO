# SSL Fusion Vintage Drive - study for the Warmth plugin (#3) and saturation in general
Started Dec 28 2026. Test file: MOTTO test signal.wav. Analysis: tools/analyze_tape.py (harmonics per staircase step, sweeps).
## Controls (screenshots + user)
Drive 1.0-11.0 (default 6.0), Density 0.0-10.0 (MIN-MAX, default 5.0), Dry/Wet Mix 0-100% (default 100), Input Trim and
Output Trim +-12 dB (default 0.0), IN (internal bypass, lit = processing), AUTO GAIN (default off), ECO mode (footer icon:
"reduced quality mode for recording and tracking"), Saturation meter 0-11, I/O meters, A/B, undo/redo, v1.3.2.
Presets: Default, Mix Bus 1-3, Parallel Bass Edge, Snare Body, Snare Edge; Producer Presets by Adrian Hall, Alan Moulder,
Caesar Edmunds, Charlie Holmes, Michael Brauer, Romesh Dodangoda, Sean Divine (incl. 808 Bass I/II), Wez Clarke.
Render plan: V1-V5 Drive 1 / 3.5 / 6 / 8.5 / 11 (Density 5); V6-V9 Density 0 / 2.5 / 7.5 / 10 (Drive 6); V10 Drive 11 + Density 10;
V11 Drive 11 + Density 0; V12 defaults + Auto Gain; V13 = V10 + ECO; V14 = V10 + Mix 50%.

## Results V1-V14 (Dec 28 2026). Zero latency in every render.
Columns: gain (dB) at -40/-24/-12/-6/0 dBFS, 1 kHz | 1 kHz H2/H3 (dB re fundamental) at -24/-12/-6/0 | 100 Hz H2/H3 at -12/0 |
sweep at -12 dBFS: gain at 20 50 100 1k 5k 10k 18k Hz | drum loop RMS change / peak dBFS
V1  Drive 1       +3.9 +3.9 +3.9 +3.9 +3.9 | -69/-103 -56/-98 -52/-96 -47/-74 | -42/-93 -47/-68 | +1.8 +2.6 +3.6 +3.9 +3.9 +3.9 +3.9 | +2.9/0.5
V2  Drive 3.5     +4.2 +4.2 +4.2 +4.2 +4.1 | -55/-100 -53/-100 -48/-76 -44/-61 | -47/-83 -44/-57 | +2.1 +2.9 +3.9 +4.2 ... +4.2 | +3.3/0.8
V3  default 6/5   +4.5 +4.5 +4.5 +4.5 +3.4 | -57/-98 -48/-79 -44/-63 -45/-48 | -48/-71 -43/-42 | +2.4 +3.1 +4.2 +4.5 ... +4.5 | +3.6/1.0
V4  Drive 8.5     +4.8 +4.8 +4.8 +3.9 +1.4 | -54/-106 -45/-65 -44/-55 -51/-27 | -45/-60 -48/-26 | +2.6 +3.4 +4.5 +4.8 ... | +3.7/0.9
V5  Drive 11      +5.1 +5.1 +4.5 +2.2 -1.9 | -50/-84 -44/-66 -51/-30 -49/-19 | -42/-47 -47/-18 | +2.1 +3.0 +4.2 +4.5 +4.4 +4.3 +4.3 | +3.3/-1.7
V6  Density 0     +0.6 +0.6 +0.8 +1.3 +4.8 | -40/-67 -29/-43 -25/-31 -35/-17 | -29/-43 -35/-18 | -11.2 +0.8 +0.8 ... +0.8 | +0.7/0.5
V7  Density 2.5   +2.0 +2.0 +2.1 +2.3 +3.2 | -52/-73 -42/-49 -41/-38 -37/-69 | -41/-49 -37/-51 | -4.7 -0.7 +1.6 +2.1 ... | +0.3/-0.9
V8  Density 7.5   +4.7 +4.7 +4.7 +4.6 +3.2 | -59/-99 -57/-65 -56/-52 -69/-48 | -52/-65 -49/-42 | +3.6 +4.0 +4.5 +4.7 ... | +4.2/1.2
V9  Density 10    +4.0 +4.0 +4.0 +3.8 +2.1 | -59/-87 -64/-59 -56/-46 -51/-37 | -51/-59 -48/-36 | +3.8 +4.0 +4.0 ... | +3.9/0.4
V10 Drive 11 Dn10 +4.6 +4.6 +3.5 +0.3 -3.5 | -65/-63 -51/-39 -49/-31 -48/-24 | -50/-38 -46/-23 | +3.6 +3.7 +3.6 +3.5 +3.3 +3.3 +3.3 | +3.5/-2.8
V11 Drive 11 Dn0  +1.2 +1.3 +6.6 +1.6 -4.3 | -30/-46 -36/-25 -38/-12 -44/-10 | -36/-25 -44/-10 | -4.6 +6.6 +6.7 ... +6.6 | +5.1/-0.2
V12 Auto Gain     = V3 minus exactly 4.3 dB everywhere (harmonics identical)
V13 V10 + ECO     = V10 in level and harmonics, but aliasing: non-harmonic energy on the 0 dBFS sweep at 5 / 10 kHz -58 / -24 dB
                    (V10: -72 / -93). ECO = no oversampling.
V14 V10 + Mix 48-50 = clean in-phase blend (+2.6 dB at -40 = average of +4.6 dB wet and dry).
Findings:
- A strong, steady 2nd harmonic is the signature: H2 sits around -45 to -57 dB at almost every level and setting, while H3 only
  rises near the top. Even-harmonic warmth everywhere, odd-harmonic crunch only when driven.
- Drive sets where soft clipping starts: at 0 dBFS, H3 goes -74 (Drive 1) -> -48 (6) -> -27 (8.5) -> -19 (11), and the gain at 0 dBFS
  falls from 0 to -6 dB relative to quiet levels (soft compression). Quiet gain rises +3.9 -> +5.1 dB with Drive.
- Density is the surprising one: it shapes DYNAMICS and LOW END together. Density 0 = expansion (gain rises with level: +0.6 dB at
  -40 to +4.8 at 0) and much dirtier (H2 -29, H3 -43 at -12 dBFS), with a low cut (-11 dB at 20 Hz). Density 10 = compression
  (+4.0 quiet, +2.1 at 0), cleaner, full lows (+3.8 at 20 Hz). Density 5 sits between.
- Drive 11 + Density 0 = the dirtiest corner: H3 -12 dB at -6 dBFS; its gain jumps around (+1.3 at -24, +6.6 at -12, -4.3 at 0).
- Quiet response: a gentle low roll-off (about -2 dB at 20 Hz at default) and flat to 18 kHz.
- Auto Gain is a fixed gain correction per setting, not dynamic.
VFD study COMPLETE.
