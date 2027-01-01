# Tier 2 EQ / tone capture (Dec 29 2026, screenshots)
Fusion HF Compressor v1.3.3: Input/Output Trim +-12 (0), Threshold +10..-10 dB (0), X-Over 3-20 kHz (6.0), Mix (100%), IN, Auto Gain (off).
Fusion Violet EQ v1.3.3: HPF OFF/30/40/50 Hz; Low freq 30/50/70/90 Hz, Low gain +-9 dB; High freq 8/12/16/20 kHz, High gain +-9 dB;
FAT, IN, Input/Output Trim +-12.
VM AirEQ Air: Air gain -18..+18 with on button; HiCut switch, Freq 20 Hz-30 kHz (1k), Q, Slope 6/12/18/24/36 dB/oct; HQ; In/Out.
VM AirEQ Earth: Earth gain -18..+18 with on button; LoCut switch, Freq 5 Hz-10 kHz (500), Q, Slope 6-36; HQ.
Harrison Mastering EQ: Trim, HPF and LPF with slope menus (6 dB default), RTA, +-4 dB display; bands added on the graph (to confirm).
X-DynEQ v1.2.1: 4 nodes (about 40 Hz, 200 Hz, 2 kHz, 10 kHz), Processing SERIES, View +-20, Phase, Step, FFT, Top Graph IN/OUT,
Focus STEREO, Phase OFF, Input / Output +-36 dB, Scale 100%, HQ.
Harrison Mastering EQ HM1 (Dec 30): no EQ curve in the render at all: flat +6.0 dB at every frequency, zero phase change, delayed by exactly 12000 samples (250 ms, not compensated by FL). The drawn curve did not reach the export. Dropped (low priority).
HM1 redo (tone track, drawn curve from the screenshot): the measured response follows the drawn line: 32 Hz -2.5, 40 -2.3, 80-125 -0.9,
250-400 +2.7..+3.2, 1k -0.7, 1.6-2k +1.4..+1.5, 3.2-4k -3.1..-3.5, 8k+ 0.0 (screenshot peaks ~-2.6 / +3.1 / +1.3 / -3.5). Zero latency,
minimum phase (no pre-ringing: -48 dB; 99.8% of the energy in the first ms). The earlier "+6 dB / 250 ms" was the MOTTO track.

## Fusion HF Compressor F1-F6 (Dec 31 2026, MOTTO track). Zero latency.
- A level-dependent high shelf: quiet audio (-40 dBFS) passes flat; loud audio loses top end above the X-Over, fast.
  Default (threshold 0, X-Over 6k): -12 dBFS sweep 2k -1.6, 4k -4.2, 8k -6.6, 18k -7.9; 0 dBFS sweep 8k -10.9, 18k -16.0. 1 kHz barely moves.
- Threshold -10: 8 kHz cut -5.6 / -10.6 / -11.5 dB at -24 / -12 / 0 dBFS (it caps at about -11..-12 dB: depth-limited, not a ratio).
- X-Over 3 kHz: reaches lower and deeper (1 kHz -2, 8 kHz -16, 18 kHz -23 at 0 dBFS). X-Over 20 kHz: only the very top (8k -2.4, 18k -6.8).
- Timing: on a -50 -> -10 dBFS 8 kHz jump the full cut lands within 5-10 ms and lets go within ~20-40 ms (fast de-esser-like).
- Mix ~50: about half the cut. Auto Gain: a fixed +6.5 dB of HF make-up when quiet (a static high boost) on top of the same cut.
- Adds a little 3rd harmonic at 1 kHz full scale (-49..-56 dB).

## Fusion Violet EQ VE1-VE9 (Dec 31 2026, tone track). Zero latency, perfectly linear (no harmonics, no level dependence).
- Default: flat, except a slight built-in air lift: +0.1 at 5k, +0.3 at 12k, +0.5 dB at 16-20k.
- Low shelf is very broad and gentle (the freq label is where it reaches near full gain, not the -3 dB point):
  +9 @ 30 Hz: 20 Hz +9.2, 50 +8.0, 100 +5.5, 200 +2.6, 500 +0.4. +9 @ 90 Hz: flat +9.4 up to 100, 200 +8.4, 500 +5.3, 1k +2.1.
  -9 @ 50 Hz mirrors it exactly (20 Hz -9.4, 100 -7.3, 200 -4.4, 500 -1.1).
- High shelf just as broad: +9 @ 8 kHz: 1k +1.2, 2k +3.5, 5k +7.3, 10k +8.9, 20k +9.8. +9 @ 20 kHz: 2k +1.0, 5k +3.9, 10k +6.9, 20k +9.0.
- FAT: no measurable change in VE7 (low +9 @ 50 + high +9 @ 12k is just the two shelves added).
- HPF 30: 20 Hz -11, 30 -3.0, 40 -0.7. HPF 50: 20 Hz -24, 30 -13.5, 40 -6.8, 50 -3.0. About 18 dB/oct, -3 dB at the marked frequency.

## AirEQ Air / Earth AA1-AE4 (Dec 31 2026, tone track). Linear, zero latency (except the 36 dB/oct HiCut: peak 32 samples late).
- Default: bit-flat.
- Air +18 is NOT a plateau shelf: it keeps rising past the knob value. 500 Hz +1.3, 1k +3.8, 2k +8.1, 5k +15.6, 10k +21.7, 20k +28.1 dB
  (about 6 dB/oct from ~1 kHz up). Air -18 mirrors it (-25.9 at 20k). The knob sets roughly the level near 5-8 kHz.
- Earth +18 likewise: 200 Hz +0.6, 100 +2.4, 50 +8.2, 30 +16.8, 20 +23.8. Earth -18 is not a mirror: -20.8 at 20 Hz with a +1.5 dB
  bump at 300 Hz (a resonant shelf).
- HiCut / LoCut: -3 dB at the set frequency; slope 6 = 6 dB/oct (HiCut 1k: 2k -7, 5k -14, 10k -20); slope 36 = 36 dB/oct (2k -36, 3k -57).
  LoCut 500: slope 6 -> 100 Hz -14, slope 36 -> 250 Hz -48.
X-DynEQ menus (screenshots): Processing SERIES / PARALLEL; View +-20 / 12 / 10 / 6 (display only); Top Graph INPUT / EXT S/C / OUTPUT /
IN/OUT / EXT/OUT; Focus OFF / STEREO / LEFT / RIGHT / MID / SIDE; Phase OFF / polarity / L-polarity / R-polarity; Scale -200..+200%
(scales every band's gain; negative = inverted curve); Input / Output +-36 dB; HQ.
X-DynEQ band panel: filter types Classic Sym., Classic Asym., Proport. 1/2/3, ConstQ Asym., ConstQ AsymR, ConstQ Inverted, ConstQ New.
Freq / Gain / Q (+ note name). Dynamics: T/Hold -60..0 dB (Auto default), Ratio 1-20:1 (3:1), Knee % (50), Range -20..+20 dB (defaults to
minus the gain, so loud passages pull the band back to flat; the second curve on the display shows the fully-moved state), Attack 0.5-500 ms
and Release 5-5000 ms (Auto; turning Auto off shows 10 / 50 ms), Hold, Mode Cmp / Exp, S/C Internal or another band, S/C Listen, Chan.

## X-DynEQ DQ1-DQ10 (Dec 31 2026, MOTTO track). Zero latency; Default is bit-transparent.
- Band 3 at 1 kHz, Q 1: bell is symmetric, the dynamic part keeps the same shape (only the depth moves).
- In DQ2-DQ9 the band only ever moved 3 dB (+6 quiet -> +3 loud; -6 -> -9; Exp: +3 quiet -> +6 loud), so Range was most likely ~-3 there
  (readout not captured). DQ10 (gain 0, Range -20, T/Hold -30, 3:1): 1 kHz cut -0.8 / -6.1 / -12.8 / -19.4 dB at -30 / -20 / -10 / 0 dBFS
  = slope 0.66 dB per dB = a true 3:1 ratio, reaching the full Range at 0 dBFS. Knee 50% spreads the start over about 10 dB.
- Auto threshold acted around -35..-25 dBFS on this material. Ratio 20:1 just makes the move sharper (same 3 dB cap).
- Attack (Auto, and 0.5 ms): full move within 5-10 ms. Release is slow: Auto about 1-3 dB per second; 5000 ms slower still.
- Scale -100%: quiet +3, loud -6 at 1 kHz (inverts the curve but not simply as a mirror: worth a closer look only if we copy it).
- Parallel = Series with one band (expected).

## VMR FG-116 Vintage (1176-style) K1-K7 (Jan 1 2027, MOTTO track). Defaults: Input -36, Output -12, Attack 1, Release 7, Ratio 4, Circuit 1, Mix 100.
- Default: +0.5 dB, only compresses near full scale (1 kHz 0 dBFS: -5.4 dB of GR). Slight colour: +0.7 at 5k, -0.5 at 19k. Zero latency.
- Input +12 (K2): clean +12.5 up to -20 dBFS, then 1 kHz at -10 / 0 dBFS = 7.3 / 16.6 dB of GR. Harmonics appear with the input drive even
  below threshold: H2 -47 / H3 -49 dB at -20 dBFS, -32 / -36 at 0 (both even and odd).
- Ratio 20 (K3) gave slightly LESS GR at these levels (like a 1176, higher ratios move the threshold up). Drum loop crest 16.0 -> 13.4-13.7.
- Attack is near-instant at every setting (full GR within 1 ms on a -50 -> -10 jump). Release: most recovers in ~10-50 ms, then the last
  ~4 dB comes back slowly over ~1-1.5 s (two-stage, program-dependent). Attack/Release 7 (K4) = least GR (crest 14.1);
  Attack/Release 1 (K5) = slow recovery, quiet passages stay down ~1-3 dB (crest 15.7).
- Circuit 2 (K6): more 2nd harmonic (H2 -39 at -20 dBFS), slightly darker top (-0.8 at 8-19k), slower-edged attack (~5 ms).
- HP sidechain (K7): lows pass through the detector less: 100 Hz at 0 dBFS -1.6 dB instead of -4.6; loop crest 12.3 (more squash on the rest).

## VMR FG-73 (Neve 1073 pre, no EQ) N1-N3 (Jan 1 2027, MOTTO track). Drive 20-80 dB (default 20), Trim +-12, polarity. Zero latency.
- Level-compensated: quiet gain stays ~0 (+0.3 at 50, +1.5 at 80). Frequency response nearly flat (+0.2 dB bump at 50-63 Hz, -0.2 at 20 Hz).
- Clean until a sharp break-up point, which drive moves down: drive 20 clean to 0 dBFS (H3 -86); drive 50 clean to -6 dBFS, at 0 dBFS
  H2 -20 / H3 -21; drive 80 breaks up from ~-20 dBFS and then caps the output near -17 dBFS (GR -6 / -11 / -17 at -12 / -6 / 0).
- Break-up is strongly EVEN: drive 80 at -12 dBFS: H2 -7, H3 -38, H4 -17 (2nd and 4th dominate), turning odd as it is pushed further
  (0 dBFS: H2 -17, H3 -11). Same at 100 Hz (lows not treated differently). Drum loop crest 16 -> 7.8 at drive 80 (heavy squash).

## VMR FG-76 Vintage Pre (V76-style) S1-S3 (Jan 1 2027, MOTTO track). Drive 3-76 dB (default 3), Trim +-12, polarity. Zero latency.
- **Always-on 2nd harmonic, even quiet:** default H2 about -75 dB at 1 kHz and a level-independent -56 dB at 100 Hz (stronger in the lows);
  grows to -48 / -47 at 0 dBFS. Slight air lift +0.3..0.4 dB from 5 kHz up.
- Level-compensated drive (quiet +0.3 at 40, +1.6 at 76). Drive 40: clean to -12 dBFS, breaks up at -6 (H2..H5 -27/-29/-32/-36), 0 dBFS
  -2 dB with H2 -14 / H3 -21. Drive 76: breaks up from -12 dBFS, softer cap than FG-73 (GR -0.6 / -3.6 / -7.2 at -12 / -6 / 0), mixed
  2nd + 3rd (-16/-14 at 0 dBFS). Loud lows squash hardest (0 dBFS: 20 Hz -15, 50 Hz -9 vs 1 kHz -7). Loop crest 16 -> 11.5.

## VMR Custom D Chorus CD1-CD4 (Jan 1 2027, MOTTO track). Defaults: Delay 5 ms, Depth 5 ms, LFO 0.25 Hz, Bias 50%, HP Cutoff 60 Hz,
Enhance 0 (max +20 dB), Mix ~50. Not the Roland Dimension D (no 1-4 modes): a flexible stereo chorus.
- Default: dry at -3 dB plus a modulated wet; at the impulse the wet sat between ~5 and ~10 ms with L and R at opposite ends of the sweep
  (L strongest at 10 ms, R at 5 ms = LFO in anti-phase between sides). Mono pink in: L/R correlation 0.65, side -4.6 dB re mid at 200 Hz-8 kHz.
- HP Cutoff keeps the lows out of the wet: 20-60 Hz side -26 dB (mono). Wet is darker and narrower above 8 kHz (side -13.5 dB).
- Random (CD2): both sides at the same ~7.7 ms at the impulse and the modulation becomes irregular (level wobble +-4 dB on a steady tone
  instead of a smooth sweep). Bias 90 (CD3): no clear change in these averages (LFO shape skew; not isolated by this test).
- Enhance +20 (CD4): the wet becomes much louder and wider: correlation -0.13, side 3 dB OVER mid in the mids, +3-4 dB level at 200 Hz-8 kHz.
  LFO rate/depth not reliably fitted (test tones too short for a 4 s LFO cycle).
