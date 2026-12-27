# Slate MO-TT: settings read from the user's screenshots (Dec 26 2026)

Easy view, all three Quick Sets: Amount 100, Low/Mid/High Amount 100, Tone Low 0.00,
High 0.00, Timings 100, Clip Off, Soft Knee, RMS. Easy-view band bars (output gain):
OTT = low and high raised, mid lower; HIP HOP = mid lowest; VOX = rising low -> high.

Advanced view, VOX Quick Set (confirmed by the user; Quick Set colours: OTT teal, HIP HOP blue, VOX purple):
- Slope 12 dB/oct (choices 12 / 24 / 48)
- Crossovers 150 Hz and 3.00 kHz
- Band output gain: low +3.0 dB, mid +12.0 dB, high +15.0 dB
- Downward (Above) thresholds: low -31, mid -34, high -38 dB
- Upward (Below) thresholds: low -54, mid -46, high -47 dB
- Ratio readouts while "Upward Ratio of all bands" was hovered: low "1 : 20.0", mid "2.00 : 1", high "2.00 : 1" (ambiguous)
- Attack / release: low 50 ms / 500 ms, mid 15 ms / 100 ms, high 2 ms / 50 ms
- Timing Style Classic; sidechain INT / BAND on all bands; input gain and stereo link sliders at centre
- Each band has Input Gain, Stereo Link, two ratio knobs (orange = downward, green/peach = upward), clip triangles
- Undo/redo, A/B, preset browser (Master, Bass, Instruments, Vocals, ...), analyzer toggles

HIP HOP (blue), Advanced view, after Reset All -> HIP HOP:
- Slope 24 dB/oct; crossovers roughly 110-120 Hz and ~4 kHz (read off the display, to confirm by measurement)
- Downward thresholds: low -22.5, mid -20.5, high -33.5; upward: low -36.0, mid -31.0, high -49.0
- Band gains: low and high a little above 0, mid at 0 (display)

OTT (teal), Advanced view, after Reset All -> OTT:
- Slope 24 dB/oct; crossovers near 90-100 Hz and ~2.5 kHz (display)
- Downward thresholds: low -33.8, mid -30.3, high -35.5; upward: -40.8, -41.8, -40.8
  (the upward set matches commonly quoted Ableton OTT preset values: consistent with Slate's "exact recreation" claim)
- Global Input Gain slider sits above centre (a positive input gain), per band too
- Reset All state = transparent apart from the crossover allpass (measured: flat magnitude, levels unchanged)

## Measured (renders B = OTT, C = HIP HOP), static gain from the staircases (gain = out - in, dB)
OTT  100 Hz: -80:+44.2 -60:+29.0 -40:+15.4 -20:+3.1 -12:-4.8 0:-16.6
OTT  1 kHz : -80:+37.7 -60:+26.3 -40:+13.9 -20:-0.4 -12:-7.0 0:-17.1
OTT  8 kHz : -80:+42.2 -60:+27.5 -40:+14.7 -20:-2.5 -12:-10.1 0:-20.7
-> upward ~4:1 with NO floor (keeps boosting down to -80 dBFS: +38..44 dB), downward ~inf:1 above threshold (output flat).
HIP HOP 100 Hz: -80:+33.0 -60:+23.5 -40:+12.1 -20:+4.4 -12:+1.3 0:-7.2
HIP HOP 1 kHz : -80:+33.3 -60:+20.3 -40:+7.4 -20:-1.4 -12:-5.9 0:-15.6
HIP HOP 8 kHz : -80:+29.1 -60:+18.4 -40:+8.1 -20:-1.3 -12:-7.7 0:-16.4
-> gentler: upward ~2.5:1, downward ~2-3:1 at low/high, steeper mid.
Reset-to-neutral render: no latency (impulse at sample 0, allpass phase only).

## OTT exact values (hover readouts, Dec 26 2026)
- Input gain +5.20 dB on each band (global slider above centre)
- Band output gain: low +10.3, mid +5.70, high +10.3 dB
- Crossovers 88.3 Hz and 2.50 kHz, slope 24 dB/oct
- Attack 44.8 / 22.4 / 13.5 ms; release 282 / 282 / 132 ms (low / mid / high)
- Upward ratio 4.17:1 all bands; downward ratio inf:1 (low), 66.7:1 (mid, high)
- Thresholds: down -33.8 / -30.3 / -35.5, up -40.8 / -41.8 / -40.8
Sanity check vs render B at 1 kHz, -80 dBFS in: 5.2 + (41.8-74.8... i.e. 33.0 dB below up-thr)*(1-1/4.17)=25.1 + 5.7 = +36.0 dB
predicted vs +37.7 measured (residual from knee / RMS detector), so the readouts and the render agree.

## HIP HOP exact values (hover readouts)
- Input gain 0 (sliders centred); stereo link 100% default (range 0-200%, shown for reference)
- Crossovers 125 Hz and 4.00 kHz, slope 24 dB/oct
- Band output gain: low +6.00, mid 0.00, high +5.00 dB
- Downward ratio 6.00:1 all bands; upward ratio 2.00:1 (low), 3.00:1 (mid, high)
- Attack 50.0 / 6.00 / 20.0 ms; release 30.0 / 60.0 / 10.0 ms
- Thresholds: down -22.5 / -20.5 / -33.5, up -36.0 / -31.0 / -49.0
Check vs render C, 1 kHz at -80 dBFS: 49 dB below up-thr * (1-1/3) = +32.7 predicted vs +33.3 measured.

## VOX remaining values
- Input gain 0.00 dB on all bands (user)
- Crossovers 150 Hz and 3.00 kHz, slope 12 dB/oct
- Downward ratio 9.00:1 (low), 12.0:1 (mid), inf:1 (high)
- "Upward" knob: low 1:20.0 shown in GREEN = downward expansion (gate-like) below threshold; mid/high 2.00:1 upward compression.
  So the lower knob runs from upward compression through 1:1 into expansion, and the colour changes (peach = upward comp, green = expansion).

## UI notes
- Dotted lines at the display's far left/right = HPF/LPF, "Off" by default, draggable inwards.
- Stereo link slider shows 0.00% .. 200% readouts.

## Ranges and behaviour (screenshots + user notes, Dec 26 2026)
- Ratio knobs (both upward and downward): fully left = 1:20.0 (green = expansion), through 1:1 and inf:1,
  to fully right = -1.00:1 (red/magenta = negative ratio: output falls as input rises past threshold). Rotary sweep.
- Thresholds: 0 to -80 dB. Upward can't pass downward: dragging one into the other pushes it along.
- Attack 0.10 ms to 5000 ms; Release 0.10 ms to 5000 ms.
- Clip level (yellow triangles, shown when Clip On): 0.00 to -80.0 dB per band, plus a global macro.
- Tone Low / High: -100 to +100 (unitless; "Add or remove low end"). Corner frequencies unknown -> from render L.
- Crossovers / filters: HPF down to 20 Hz, LPF up to 19.8 kHz then "Off". Crossovers push each other like thresholds.
- Up to 5 bands: grey "+" on the display, or keep dragging from the dotted ends. New bands start at 0.00 dB gain.
- Display height adjustable (two short stripes under the display).
- Sidechain filtering toggle: BAND <-> WIDE (per band and global).
- Timings 10%..1000% (manual). Stereo link 0..200%.
- STILL MISSING: Input Gain min/max, band output gain min/max.
- Band output gain: -24 to +24 dB. Global Input (left knob) and Output (right knob): -24 to +24 dB.
- Amount 50% (OTT): input gain sliders, band output gains and both ratios all move toward neutral
  (screenshot: bars about half height, ratio knobs less rotated). Matches the manual: Amount scales ratios, input and output gain.

## Render results D-L (motto/tools/analyze_all.py), key findings
- Static gain law (dB gain at input -70/-50/-30/-20/-10/0):
  OTT     1k: +31.4 +19.1 +8.2 -0.4 -8.6 -17.1 | VOX 1k: +27.1 +17.2 +10.0 +3.5 -4.2 -12.8 | HIP HOP 1k: +26.8 +14.0 +2.4 -1.4 -7.4 -15.6
- Pink noise in -63/-43/-23/-15 dB RMS -> OTT out -34.6/-27.8/-22.4/-22.4 (48 dB range squeezed to 12 dB).
- Sweep at -40 dBFS through OTT: flat within about +-1.5 dB (it flattens the spectrum).
- G Hard knee: differs from soft only near the thresholds (up to ~2 dB at -30 dBFS, 100 Hz).
- H Peak detection: static nearly the same, but the drum loop peaks at +6.7 dBFS (B: -4.4): peak mode lets the gain
  move inside each cycle / with transients -> much spikier output. Loop RMS +1.2 dB.
- I Clip On: identical to B -> default clip level is 0 dBFS per band, never reached here.
- E Smooth: loop peak -8.9 dBFS (tighter). F Smack: loop peak +1.2 dBFS (transients pushed through). Both also shift
  the 1 kHz static curve up by 3-5 dB near -20 dBFS (detector change, not just speed).
- J Amount 50%: every gain roughly halved in dB (e.g. +36.6 -> +19.0 at -70) -> Amount scales the curve in dB.
- K Stereo link 0%: L/R difference in the L-20/R-26 section collapses from -6.00 to -0.15 dB (each side squashed alone);
  100% keeps the -6 dB balance (true linked detection).
- L Tone Low +100 / High +100: about +6 dB at 100 Hz at EVERY level, including fully compressed -> the tone shelves sit
  AFTER the compressors. Low shelf below ~150 Hz (+7 dB at 40-80 Hz); high around +4..+7 dB from 5 kHz up.
- Attack/release: the 5 ms-frame estimate (~5-10 ms to 63%) is too coarse; refit with 1 ms frames per band in the model fit.
- Per-band Input Gain sliders: -24 to +24 dB (user, Dec 26).
- Timing Style (Classic / Smooth / Smack) does NOT change the attack/release readouts -> the styles change the
  detector/envelope shape, not the nominal times.
MO-TT capture list COMPLETE (Dec 26 2026): screenshots of all 3 Quick Sets, ranges, renders A-L.
- Per-band Input Gain sliders: -24 to +24 dB (user, Dec 26 2026).
- Timing Style (Classic/Smooth/Smack) does NOT change the attack/release readouts -> the styles change the
  detector/envelope curve shape, not the times. Model them as envelope shapes on the same nominal times.

MO-TT capture list COMPLETE (Dec 26 2026): all three Quick Sets read, ranges read, renders A-L measured.

## Preset files (.epf) - format and first decodes (Dec 26 2026)
- Plain XML (`<package>` / archive "MOtt-preset" / section ParameterValues), each parameter a normalised float64 0..1,
  plus attributes (factoryPreset, pluginId 1297052788, tags, pluginVersion). ColorTheme (uint32) = the Quick Set colour (0 = OTT teal), cosmetic.
- Mappings confirmed so far:
  thresholds dB = 80*v - 80; attack/release ms = 0.1 * 50000^v (log 0.1..5000);
  gains dB = 48*v - 24; crossovers / band ends Hz = 20 * 2^(10 v) (checked against the Phasy Trickery screenshot: 25, 50, 100, 200 Hz);
  two-way switches stored 0.25 / 0.75 (SoftKnee 0.25 = Hard knee, PeakRMSMode 0.75 = RMS, Clip 0.25 = off, band State 0.75 = on);
  3-way TimingsStyle 1/6 = Classic; Slope 5/6 = 48 dB/oct; Tone v=0.75 -> +50.
  Ratios: DownwardRatio 0.0 and UpwardRatio 0.31889 both read 1:1 (white, straight) in the screenshot. Rest of the curve to calibrate from Quick Set preset files.
- Phasy Trickery (factory, FX): bands span only 25 Hz - 200 Hz (LowEnd 25 Hz, crossovers 50 / 100 Hz, HighEnd 200 Hz), 48 dB/oct,
  all ratios 1:1, band gains -3 / -6 / -3 dB, Tone Low +50. Outside the band range the signal passes untouched (the outer regions
  have their own gain, LowEndGain/HighEndGain, 0 dB here). Render: no level dependence at all; -1.3 to -1.9 dB around 60-150 Hz,
  +0.7 dB near 30 Hz, flat above 300 Hz. So the band ends are NOT cut filters: they bound the processed region.
- Re-rendered Quick Sets (OTT/HIP_HOP/VOX.wav) are bit-identical to B/C/D: MO-TT renders deterministically.

## Factory preset study (53 presets, Dec 26 2026) - patterns only (no preset values in this repo)
Crossover mapping corrected: Hz = 20 * 1000^v (matches OTT's 88.3 Hz / 2.50 kHz exactly; 20000 = band end Off).
Timings % = 10 * 100^v. Ratio calibration points so far: downward knob 0 = 1:1, 0.4905 = 66.7:1, 0.5 = inf:1
(Over OTT keeps OTT's ratios); upward knob 0 = 1:20 expander, 0.31889 = 1:1. Rest pending the Quick Set preset files.
- Categories: Master 7, Bass 9, Instruments 12, Vocals 5, Drums 13, FX 7.
- Detection RMS in 52 of 53 (Peak only in one master preset). Soft knee in most, hard in about 8. Timing: Classic mostly,
  Smack on HIP HOP-derived presets (808, drum, master smack), Smooth on two airy/enhancer presets. Timings 28%-359%.
- Families: OTT-derived (OTT thresholds/times, +5.2 dB input), HIP HOP-derived (its thresholds/times, 0 dB input), and custom.
- +5.2 dB band input gain is the default habit; Clip On in about half (bass, drums, vocals, instruments) as character.
- Crossovers mostly 90-250 Hz and 2-4.7 kHz; bass presets move the low crossover to 384-607 Hz with 48 dB/oct.
- Band ends used as range limits: vocals 80-111 Hz to 14-17 kHz, some masters 30-60 Hz.
- FX tricks: gating by setting the upward knob to its expander end (v=0) on mid/high bands; muting a band with -24 dB output;
  stereo link 175% (crossed) on a hyper synth preset; per-band Amount 40% on a drum bus.
MOTTO takeaways: same six categories; band ranges as a feature; gate/expander presets; clip as a tone tool; link > 100%.

## Ratio knob mapping (solved Dec 26 2026 from the user's saved OTT / HIP HOP / VOX presets)
Let c = 1 - 1/R ("compression amount": 0 = 1:1, 1 = inf, 2 = -1:1, negative = expansion). Shared skew K = 0.776.
- Downward knob: v in [0, 0.5]: c = (2v)^K  (0 = 1:1, 0.5 = inf). Fits 6, 9, 12, 66.7 and inf within 1.3%.
  v 0.4936 = 101:1, which the UI shows as "inf" (VOX high band) -> the readout says inf from about 100:1 up.
- Upward knob: 0 = 1:20 expander, 0.318892 = 1:1; v in [0.318892, 0.6594]: c = ((v - 0.318892)/0.3406)^K. Fits 2, 3, 4.17 within 0.7%.
- Upper halves (inf -> -1:1) assumed mirror-symmetric: c = 2 - (distance from 1 / segment width)^K. UNVERIFIED (no preset uses them).
- Expander segment (upward knob below 0.3189) NOT calibrated yet; factory presets use it 54 times (gates). Needs hover readouts.
- User-saved presets store switches as 0 / 1 (factory files use 0.25 / 0.75 bin centres); Slope 0 / 0.5 / 1 = 12 / 24 / 48.
- ColorTheme: 0 OTT, 1 HIP HOP, 2 VOX. User presets save the colour of the Quick Set they came from.
- Spectrum analyzer (screenshot): filled spectrum behind the bands plus each band's filter response curve drawn over it,
  per-band level meters inside the band columns.
- Expander calibration point 1 (Buss Driver hover, Dec 26 2026): upward v = 0.1794 reads "1 : 2.00".
  Candidate curve c = -19 * ((0.318892 - v)/0.318892)^3.56 (fits 0 -> 1:20 and 0.1794 -> 1:2); predicts
  0.0846 -> about 1:7.4 and 0.0216 -> about 1:15.8. To confirm with Bass Enhancer (low) and Sparkle Punch (mid).
- Expander segment SOLVED (Bass Enhancer / Sparkle Punch hovers): upward v < 0.318892 reads 1:s with
  s = 1 / (1 - 0.95 * x^K), x = (0.318892 - v)/0.318892, K = 0.776. Checks: 0.0216 -> 1:10, 0.0846 -> 1:4,
  0.1179 -> 1:3, 0.1794 -> 1:2, 0 -> 1:20. (The earlier power-law candidate was wrong.)
- Negative segment VERIFIED: upward v 0.7657 reads -4.00:1, as the mirror-symmetric formula predicts (-3.97).
- Timings is piecewise linear, not log: v 0..0.5 -> 10..100 %, 0.5..1 -> 100..1000 % (checked: 0.389 -> 80, 0.778 -> 600).
Every MO-TT parameter now decodes. Capture list and preset study COMPLETE.
