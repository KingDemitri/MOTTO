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
## Results B0-B10 (Dec 29 2026)
- B0 (all off) and B1 (defaults) are bit-identical to the input: defaults are neutral, zero latency.
- Bass Character IS a pitch-tracking harmonic EQ. Body +12 (on harmonic 1): every steady tone from 40 to 120 Hz gets exactly +12.0 dB
  on its fundamental; 160, 240, 320 Hz get nothing (tracking range ends between 120 and 160 Hz). On the 110 Hz saw: harmonics 1-12
  +12.0 +7.1 +4.2 +2.7 +1.9 +1.4 +1.0 ... (Q 1 bell measured in harmonic numbers). Level-independent up to -8 dBFS (+11.2), +8.1 at 0 dBFS.
  Odd quirk: the 80 Hz tone got +19.9 (B2) / +13.6 (B10), about 7.9 / 6.4 dB more than the others; cause unknown.
- Clarity +12 on harmonic 5 (Q 1): saw harmonics +1.9 +5.4 +8.7 +11.2 +12.0 +11.4 +10.3 +9.1 +8.0 +7.1 +6.3 +5.7.
  Q 10: only harmonic 5 (+12.0; neighbours +2.1 / +2.8). Shelf (BELL off): rises from harmonic 3 to +11.9 by harmonic 12.
- C dragged to harmonic 2 (+12): h2 +12.0, h1 +7.0, h3 +9.8.
- B6 / B7 (compressor) changed nothing: probably Depth set to 0 dB (empty bar) rather than its deepest. To redo with Depth fully down.
- Chorus (B8 default, B9 max): output stays mono (L/R correlation 1.00); combing against the dry. The detailed numbers are unreliable
  (the latency finder can't lock onto a modulated signal).
- Redo (Depth bars fully down, Sensitivity +24): the spectral compressor only acts on loud material. 100 Hz staircase untouched up to
  -16 dBFS; B6 (knee 15, release 20 ms): -2.1 dB at -8 dBFS, -12.4 at 0 dBFS. B7 (knee 1, release 10 ms): -15.2 at -8, -21.8 at 0.
  -12 dBFS steady tones untouched. Drum + bass loop: RMS -4.5 dB, crest 10.3 -> 14.6 dB in B7 (bass body pulled down, kick peaks pass).
  The knee width matters a lot: knee 15 dB starts gently, knee 1 bites hard right at threshold. Bass Flow study COMPLETE.
