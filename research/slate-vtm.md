# Slate Virtual Tape Machines - study for the Warmth / tape plugin (#3)
Started Dec 27 2026. Test file: MOTTO test signal.wav. Analysis: tools/analyze_tape.py.

## Controls (screenshots)
Front: Settings, Process/Bypass, group selector (Ungrouped, Group 1-8), Input and Output (0.00 dB default, linked by default),
VU meters, Bias High / Normal / Low (default Normal), Speed 30 / 15 ips (default 30), Machine 2" 16 Track / 1/2" 2 Track
(default 16 Track), Tape FG456 / FG9 (default FG456). No presets.
Settings: Noise Reduction -80..0 dB (default -24), Wow & Flutter 0-100% (default 25%), Bass Alignment -6..+3 dB (default 0),
Calibration Levels: Global -24..-6 dB (default -15 dB = 0 VU), Group 1-8 +-6 dB relative, Hiss Automute (on), VU Ballistics
Fast / Mid / Slow, Default Group.
Base for T1-T12: Noise Reduction -80 dB, Wow & Flutter 0%, everything else default.

## T1 (base: 16 Track, FG456, 30 ips, Normal)
- No latency (lag 0). Small level lift +0.7 dB at normal levels.
- Very clean below 0 VU: 100 Hz H3 -81 dB at -24 dBFS, -69 at -18, -58 at -12, -51 at -6 (about 11 dB more H3 per 6 dB: cubic
  law), H2 under -90. At 0 dBFS it jumps: H3 -31, H2 -40 (100 Hz); H3 -27, H2 -37 (1 kHz).
- Response (quiet sweep): -7.9 dB at 20 Hz, -2.6 at 30, head bump +1.7 at 50-63 Hz, flat +0.6..+0.8 from 100 Hz to 5 kHz,
  0 at 8 kHz, -1.3 at 12k, -2.9 at 18k. Same at -12 dBFS.
- At 0 dBFS the highs saturate: 8k -2.0, 10k -3.9, 12k -6.1, 15k -9.6, 18k -12.9 dB (tape HF compression); the 8 kHz
  staircase loses 1.7-2 dB at -3/0 dBFS.
- Drum loop: RMS +0.9 dB, peak -4.1 dBFS (input -3.0).
