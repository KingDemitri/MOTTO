# SSL LMC+ v1.5 - study (drum crush; Beat plugin, Shardfall, and the "Rachel" pluck chain)
Started Dec 28 2026. Test file: MOTTO test signal.wav.
## Controls (screenshots + user)
Input Gain -20..+20 dB (default 0.0); Output Gain -20..+20 dB (default +6.0 dB); Amount 0-100% (default at 12 o'clock, ~50%);
HPF 15-500 Hz, LPF 3-30 kHz, filter IN switch (lit by default); tooltips give no detail on whether filters act on the trigger or the sound.
S/C EXT (external sidechain), S/C LISTEN; SCOOP = "inverts the phase of the wet signal"; SPLIT = "subtracts the selected EQ band from the
dry signal"; Mix 0-100% (default 100); AUTO (output auto gain, off); IN (bypass); compression meter 0-24 dB.
Presets: Default, Banana Split, Crispy, Crunchy, In The Air Tonight, Scoop 'n' Split, Squeeze Me, You Auto Try This.
Defaults (user readouts): HPF 15.0 Hz, LPF 30.0 kHz, Amount 50%.

## L1-L13 results (Dec 28 2026). Zero latency.
- Static curve: below threshold the gain is just the Output Gain (+6 dB); above threshold a fixed 4:1 ratio with a hard knee.
  Threshold moves 12 dB per 25% of Amount: T = 0.8 - 0.48 x Amount% dBFS (0% ~ +0.8 = no compression; 25% -11.2; 50% -23.2;
  75% -35.2; 100% -47.2). Fits every staircase point (1 kHz gain at -60/-40/-24/-12/-6/0 dBFS:
  L3 50%: +6.0 +6.0 +6.0 -2.4 -6.9 -11.4; L5 100%: +6.0 +0.6 -11.4 -20.5 -25.0 -29.6).
- Attack about 1 ms (63% in 1 ms, 90% in 2 ms at 1 kHz; a small 1-2 ms overshoot). Release is fast and runs at a roughly
  constant rate in dB: about 10 dB recovered in 15 ms (Amount 50) and 28 dB in 38 ms (Amount 100), ~0.7 dB per ms.
  That fast, linear-in-dB release is what makes it breathe and pump.
- A constant 3rd harmonic around -48 dB at 1 kHz whenever it compresses (gain riding inside the waveform), none below threshold.
- Drum loop crest: 15.1 dB at 50% (input 16.0), 25.9 dB at 100%: at full Amount the body is crushed by ~20 dB while the 1 ms
  attack still lets the very first edge through.
- HPF / LPF shape BOTH the sound and the trigger: HPF 500 cuts the output lows (-21 dB at 20 Hz, -8 dB at 100 Hz) and 100 Hz no
  longer gets compressed; LPF 3 kHz rolls off the top (-6 dB at 10 kHz, -16 dB at 18 kHz). Default 15 Hz HPF = -2 dB at 20 Hz;
  Filter IN off = flat.
- SCOOP = exact polarity inversion of the wet (sum with the default render nulls completely). SPLIT and SCOOP do nothing audible
  at Mix 100% with the filters wide open; they need Mix below 100% (and a band for Split) -> extra renders L14-L16.
- Mix ~50%: gains blend to +2.8 / +1.7 / +1.1 dB at -12 / -6 / 0 dBFS (parallel compression).
- AUTO: adds about +4.5 dB at Amount 50 (static, not dynamic).

## L14-L16 (Mix ~50%)
- L14 Scoop + Mix 50: below threshold the dry and the inverted wet cancel (1 kHz -36.6 dB; the cancellation is weaker at the
  extremes, -4.7 dB at 20 Hz and -43 dB at 18 kHz, because the wet passes the 15 Hz / 30 kHz filters). Above threshold the wet is
  turned down, so what remains is "dry minus compressed": only the part the compressor removed comes through (-4.2 / -2.2 /
  -1.3 dB at -12 / -6 / 0 dBFS). Scoop + parallel = a transient / loudness extractor. The +6 dB output gain applies after the mix.
- L15 Split + Mix 50, HPF 200 / LPF 5k: quiet signals pass flat (+0.3 dB). Loud signals are compressed only inside the band:
  0 dBFS sweep 100 Hz -1.0, 200 -3.1, 500 -9.2, 1k -13.7, 2k -9.5, 5k -3.1, 10k -0.8. Split = band-only compression; everything
  outside HPF..LPF stays dry. A one-band multiband.
- L16 Scoop + Split + Mix 50, same band: quiet about -1 dB flat; loud signals carved deeper in the band (1 kHz -24.5 dB at 0 dBFS),
  like a dynamic EQ cut that only acts on loud parts of the band.
LMC+ study COMPLETE.
