# Harrison Tape Saturator v1.2.1 - study for the Warmth plugin (#3)
Dec 29 2026. Test file: MOTTO test signal.wav.
Controls (screenshot): Fidelity Best / High / Good / Average / Low (default High); Speed 60 / 30 / 15 / 7.5 / 3.75 / 1.875 ips
(default 15); Drive -20..+20; Flutter 0-100, Dropouts 0-100, Hiss -90..-30 dB, each with its own switch and light; Input and Output
+-24 dB; a two-position switch at top right (unknown). Render plan H1-H16 with Flutter / Dropouts / Hiss switched off unless tested.
Defaults (user): Flutter 20%, Dropouts 50%, Hiss -60 dB, all three switched off; Drive 0.
## Results H1-H16 (Dec 29 2026). Zero latency except Flutter (8 samples).
- NO tape EQ at all: a -40 dBFS sweep is flat within 0.0 dB at every Speed and Fidelity (no head bump, no HF loss).
- Odd harmonics only (H2 below -160 dB): symmetric saturation. Default (High, 15 ips, Drive 0) H3 at 1 kHz: -75 / -51 / -39 / -26 dB at
  -24 / -12 / -6 / 0 dBFS; gain at 0 dBFS -1.2 dB.
- Speed changes only the loud-treble compression (0 dBFS sweep at 5k / 10k / 15k): 60 ips -1.1 / -1.8 / -5.8, 15 ips -1.8 / -3.5 / -6.6,
  1.875 ips -4.1 / -6.2 / -7.9. Fidelity changes distortion a little (Low: H3 -20 at 0 dBFS, -44 at -12; Best -27 / -52).
- Drive is level-compensated (quiet gain unchanged): +10 -> H3 -14 at 0 dBFS, 0 dBFS gain -8.8; +20 -> H3 -14 from -12 dBFS up and a hard
  output cap (gain -6.8 at -12, -18.8 at 0); loud treble -22..-27 dB. -20 = essentially clean (H3 -67 at 0 dBFS).
- Flutter 100%: pitch swings about +-3.4% (68 Hz peak-to-peak on 1 kHz) at ~6.6 Hz: a strong warble, far beyond VTM's 0.04%.
- Dropouts 100%: random level dips up to about -4 dB (5% of 10 ms frames below -0.9 dB) with small pitch jumps.
- Hiss at -60: a -72 dBFS noise floor, present in silence too (no automute).
