# SSL SubGen v1.2.2 - study for Basser (#sub rebuild)
Dec 29 2026. Test file: Sub test signal.wav (tools/make_subtest.py).
Controls (screenshot): 4 bands at 20 / 40 / 80 / 160 Hz (bands 2 and 3 on by default), each with level (-60..+12 dB), Freq, Width
(1.00 default = max, user), on/off, listen; Drive 1-11 with Mode (PRE) and on/off; Compress 0-100% + Make-up 0..+32 dB with on/off;
Mix (dry..wet); Input / Output +-24 dB; a top range bar 15 Hz..16 kHz with two handles (low and high filter cut-offs, user).
Renders: S1 default; S2-S5 band 1-4 alone at +12; S6 Drive max; S7 Compress 100%; S9 Mix 50%; S10 / S11 low / high filter cut-off
(values not yet given). No S8: Width 1.00 is already the maximum.
## Results
- Generates EXACTLY one octave down (f/2 only; nothing at f/3 or f/4), and passes the input untouched (0.0 dB at every frequency).
- The generated sub is a SQUARE-like wave: its 3rd harmonic sits at -9 to -10 dB re the sub (a square wave's is -9.5 dB): a classic
  flip-flop octave divider, then shaped by the band filters.
- Sub level tracks the input level exactly (staircase -48..0 dBFS: sub = input -4 dB at default, perfectly linear, no gate).
- Bands act on the generated sub's frequency: band 1 (20 Hz) serves 40-60 Hz inputs, band 2 (40) 60-120 Hz, band 3 (80) 100-240 Hz,
  band 4 (160) 240-320 Hz. At +12 a band gives the sub about 13-14 dB above the input; one octave away about -21 dB, two octaves -40 dB+.
- Default (bands 2+3): sub at -11 to -21 dBFS for -12 dBFS inputs from 60 to 240 Hz (+1 to -9 dB re input), weaker at 40 and 320 Hz.
- Drive max: the sub is limited to a constant -22 dBFS once the input passes about -24 dBFS (same level at every frequency).
- Compress 100% (make-up 0): sub held near -35 dBFS once the input passes about -32 dBFS (very high ratio).
- Mix 50%: dry turned down 6 dB, sub unchanged (wet stays full up to 50%).
- S10 / S11: S10 cuts the whole output more the higher the frequency (40 Hz -17 dB ... 320 Hz -71 dB); S11 mutes everything
  (-110 dB and below). Setting values needed to interpret.
- S10 = high filter cut-off at its minimum (0.02 kHz), low filter at 0.01 kHz: a low-pass on the WHOLE output (dry and sub) at 20 Hz,
  falling about 18 dB per octave (40 Hz -17, 80 -35, 160 -53, 320 -71 dB): a 3rd-order slope.
- S11 = low filter cut-off pushed to the top (~15-22 kHz): a high-pass that removes everything (-110 dB and below).
  So the top range bar = output high-pass and low-pass filters on everything, not a trigger range. SubGen study COMPLETE.
