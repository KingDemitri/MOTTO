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

## T2-T7 (Dec 28 2026). All have zero latency (impulse peak at sample 0).
Columns: gain at -12 dBFS (1 kHz); 1 kHz H2/H3 dB re fundamental at -12 / -6 / 0 dBFS; 100 Hz H2/H3 at -6 / 0;
quiet sweep (-40 dBFS) at 20 30 50 63 100 1k 5k 10k 15k 18k Hz; 0 dBFS sweep at 10k 15k 18k; drum loop RMS change / peak.
| T1 16tr FG456 30 | +0.74 | -125/-59 -125/-55 -37/-27 | -93/-51 -40/-31 | -7.9 -2.6 +1.7 +1.6 +0.7 +0.7 +0.6 -0.6 -2.2 -2.9 | -3.9 -9.6 -12.9 | +0.9 / -4.1 |
| T2 16tr 15 ips | +1.33 | -143/-59 -122/-45 -34/-22 | -100/-47 -33/-19 | -0.2 +2.6 +2.0 +2.1 +1.9 +1.3 +1.0 +0.7 +0.3 -0.3 | -5.8 -11.3 -14.1 | +1.9 / -3.0 |
| T3 16tr FG9 | +0.47 | -117/-51 -109/-42 -42/-43 | -80/-40 -41/-47 | -7.3 -2.7 +0.6 +0.3 +0.1 +0.4 +0.5 +1.5 +2.6 +2.7 | -2.5 -5.9 -8.1 | +0.3 / -2.9 |
| T4 2tr FG456 30 | +0.77 | -52/-49 -51/-40 -23/-25 | -50/-40 -24/-27 | -7.0 +1.9 +3.2 +1.0 +0.6 +0.7 +0.1 +0.4 +1.6 +1.8 | -2.8 -5.1 -7.1 | +1.9 / -2.6 |
| T5 2tr 15 ips | +1.23 | -54/-51 -55/-44 -21/-22 | -53/-43 -20/-22 | -2.8 +2.4 +1.4 +1.6 +1.2 +1.1 +0.9 +0.6 +0.5 +0.1 | -3.0 -7.1 -11.7 | +1.0 / -2.6 |
| T6 2tr FG9 | +1.42 | -69/-62 -58/-48 -37/-28 | -58/-52 -36/-28 | -5.1 +3.0 +3.8 +1.7 +1.6 +1.4 +0.6 +0.5 +1.9 +2.3 | -2.1 -3.7 -4.8 | +2.5 / -1.5 |
| T7 16tr In +6 / Out -6 (linked) | +0.80 | -125/-55 -37/-27 -35/-13 | -40/-31 -35/-13 | identical to T1 | -8.3 -13.9 -17.2 | +0.9 / -4.2 |
Findings:
- 16 Track is odd-harmonic only until 0 dBFS (H2 below -120 dB), then H2 appears. 2 Track carries a steady 2nd harmonic around
  -50 dB at EVERY level (-52 at -12 dBFS): the 2-track's character is even-harmonic colour, not just more drive.
- 15 ips: no low cut (20 Hz -0.2 vs -7.9 at 30 ips), a broader low lift (+2 dB 30-100 Hz), +1.3 dB more level, more distortion
  (H3 -45 vs -55 at -6 dBFS) and stronger treble compression when loud.
- FG9 (16 Track): more H3 at moderate levels (-51 / -42) but LESS at 0 dBFS (-43 vs -27): softer onset, more headroom;
  brighter top (+2.7 dB at 18k) and much less treble compression when loud (-8 vs -13 dB at 18k).
- 2 Track: bigger head bump (+3.2 dB at 50 Hz FG456, +3.8 FG9), brighter top (+1.8..2.3 at 18k), less treble compression.
- Linked Input +6 / Output -6 = identical at low level, saturation onset moves 6 dB lower (H3 -13 dB at 0 dBFS in).
- Input range: max +18 dB (user readout, Dec 28 2026); linked Output mirrors it (-18 dB).

## T8-T14 (Dec 28 2026). Same columns as above; 1 kHz H2/H3 now at -24 / -12 / -6 / 0 dBFS.
| T8 Input +18 / Out -18 | -4.11 | -125/-55 -35/-13 -40/-10 -45/-10 | 100 Hz -12..0: -35/-13 -41/-11 -49/-10 | quiet sweep = T1 | 0 dBFS HF -19.9 -25.3 -26.8 |
| T9 Bias High | +0.64 | -165/-99 -138/-54 -113/-49 -38/-25 | -111/-83 -87/-52 -40/-27 | ... 10k -0.9 15k -2.5 18k -3.3 | -6.2 -12.7 -16.3 |
| T10 Bias Low | +0.75 | -141/-75 -119/-52 -110/-42 -37/-32 | -91/-53 -82/-43 -40/-39 | ... 5k +0.1 10k -2.4 15k -6.0 18k -7.8 | -2.5 -7.9 -11.0 |
| T11 Bass Align -6 | +0.73 | = T1 | = T1 | 20 -12.8, 30 -8.3, 50 -2.1, 63 -1.4, 100 -0.4, rest = T1 | = T1 |
| T12 Bass Align +3 | +0.74 | = T1 | = T1 | 20 -5.7, 30 0.0, 50 +3.1, 63 +2.6, 100 +0.9, rest = T1 | = T1 |
- T8 (+18 drive): heavily saturated: H3 about -10 dB from -12 dBFS up, level squashed 4 dB at -12 dBFS even after the -18 output,
  treble at 0 dBFS down 20-27 dB.
- Bias High: much cleaner at low levels (H3 -99 vs -81 at -24 dBFS) but slightly darker and more treble loss when loud.
  Bias Low: dirtier (H3 -42 vs -55 at -6 dBFS) and darker at low level (-7.8 dB at 18k) but less treble squash when loud.
- Bass Alignment: a low shelf below ~100 Hz: -6 setting = about -5 dB at 20-30 Hz and -4 dB at 50 Hz vs T1; +3 = about +2.6 dB
  at 30 Hz and +1.4 dB at 50 Hz. Nothing above 100 Hz changes.
- Wow & flutter (1 kHz staircase, per 0.4 s step frequency + phase wobble inside each step): 0% = none at all;
  25% = 0.022% frequency spread, 0.022 rad phase wobble; 100% = 0.044% spread, 0.091 rad wobble (about 14 microseconds of timing jitter
  at 1 kHz). Flutter scales roughly linearly with the knob; even 100% is subtle (pro-machine territory).
- Hiss (Noise Reduction -24 default): about -100 dBFS under signal; with Hiss Automute on, silence is fully muted (-160 dBFS).
- CHECKS: T13 was meant to be the plugin defaults but its response and harmonics match T6 (2 Track + FG9) almost exactly, so it was
  rendered on 2 Track / FG9 with default noise and wow settings. T14 matches T1 except it carries hiss like T13 (Noise Reduction
  probably left at -24). Neither affects what they were for (hiss and wow).
VTM study COMPLETE.
