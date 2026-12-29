# Harrison Bass Flow - study for Basser
Dec 29 2026. Test file: Sub test signal.wav.
## Controls (screenshots + user)
- Spectral Bass Compressor (on by default): Knee 1-30 dB (default 15), Release 10-500 ms (default 20), Makeup -24..+24 dB (default 0),
  6 bands 12-45 / 45-150 / 150-350 / 350-1k / 1-3k / 3-8k Hz, each with Depth (0 to about -18 dB) and Sensitivity +-24; Ext Key In.
- Bass Character (on by default): Body and Clarity, each Gain -12..+12 dB (default 0), Q 0.1-10 (default 1.00), IN, BELL;
  the display is a harmonic ruler (1..16) with Body sitting on harmonic 1 and Clarity on harmonic 5: a pitch-tracking EQ on harmonics.
- Chorus (off by default): Detune 0.1-10 cents (default 0.1), Delay 10-100 ms (default 10), Mix 0-100% (default 50).
- Equalizer: HP (A), 5 bells (50, 150, 460 Hz, 1.5k, 5k, Q 3), LP (B), +-9 dB display; Output trim +-15 dB; RTA with Decay
  0-60 dB/s (default 30) and Length.
- Master: polarity, Input and Output +-24 dB, Routing order Chorus > Bass Character > Compressor > Equalizer (reorderable), Solo/Listen.
- B and C nodes drag freely: vertical = Gain, horizontal = position along the harmonic ruler (C can go past harmonic 16), scroll = Q;
  tooltip shows gain and Q only (no harmonic number). BELL off = shelf: Body becomes a low shelf, Clarity a high shelf, Q greyed out.
  Q 10 = narrow peak on one harmonic; Q 0.1-0.6 = broad tilt across many harmonics.
