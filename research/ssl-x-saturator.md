# SSL Native X-Saturator v6.9.3 - study for the Warmth plugin (#3)
Dec 29 2026. Test file: MOTTO test signal.wav. Files named XS1.. (X1.. was X-Phase).
Controls (screenshot): Depth 0-100%, Harmonics 2nd..3rd (blend knob), Drive -12..+24 dB, Mix dry..wet, Shape -50%..+50%,
+6dB button, Input and Output gain -30..0 dB, VU-style meter -60..+6 dB.
Defaults (user): Drive 0.0 dB, Depth 50%, Harmonics 50%, Shape 0%, Mix 100%, Gains 0. Tooltips: Depth = level of the harmonics
injected back into the signal; Shape = overtones in the high spectrum (-50% subtle and smooth, +50% aggressive); +6dB = headroom
above the saturation point.
## Results XS1-XS12 (Dec 29 2026). Zero latency; frequency response flat (about -0.3 dB at 20 Hz).
1 kHz harmonics H2/H3/H4/H5 (dB re fundamental) at -24 | -12 | 0 dBFS:
- Default: -66 -68 -85 -93 | -59 -49 -85 -77 | -46 -25 -86 -72; level +1.9 dB (quiet) to +0.5 (0 dBFS).
- Harmonics full 2nd: H2 -55 / -46 / -34 (H3 still -25 at 0 dBFS from the clip). Full 3rd: no even harmonics at all.
- Depth 0: perfectly clean, 0.0 dB. Depth 100: +3.5 dB, H3 -19 at 0 dBFS. -> a PARALLEL design: dry + a generated harmonics path.
- Drive is NOT level-compensated: +12 = +13.9 dB at quiet levels but only +2.0 at 0 dBFS (H3 -10, H5 -16: heavy); +24 = +25.9 quiet,
  +2.1 at 0 dBFS; -12 = -10 dB and much cleaner.
- Shape -50 / +50: both add upper harmonics compared with 0 (H5 at 0 dBFS -38 / -39 vs -72); +50 also adds +3.4 dB level and more H2/H3.
- +6dB: identical to the default at these levels (only matters when pushed into the ceiling). Mix ~50: halfway in level and harmonics.
X-Saturator study done.
