# Slate VerbSuite Classics (LiquidSonics Fusion-IR) - study for the 480L-style reverb (#10)
Started Dec 26 2026. Test file: tools/make_reverbtest.py -> "Reverb test signal.wav". Analysis: tools/analyze_reverb.py.
(Kept in the MOTTO repo until #10 has its own repo.)

## UI (screenshots)
Knob scales: Attack 0-150 (40 at top), Predelay 0-350 (80 at top), Chorus 0-100 (50 at top), Width -6..+6 dB (0 at top),
EQ Low/Mid/High +-18 dB with an EQ on/off switch, Gain +-24 dB, Dry/Wet 0-100. Display shows Unit / Type / Name / Decay (s).
Big Decay knob. Device browser filters: Unit (FG-16X, FG-224, FG-224XL, FG-3000, FG-3500, FG-480, ...), Type (Ambiences,
Chambers, Generics, Halls, Non-Linears, Plates, ...), Length (1-2, 2-5 s), then device list with a decay column.
FG-480 Halls seen: Auto Park 4.00 s, Jazz Hall 2.00, Large Church 5.00, Large Hall 3.00, Large+Stage 3.00, Medium Hall 2.00 (list continues).

## Renders (100% wet confirmed: nothing at the impulse sample)
R1 FG-480 Plates "A Plate" (display 1.87 s): first energy 4.4 ms, biggest peak 28 ms. T30 broadband 2.13 s;
   by octave 63 Hz 1.37 / 125 1.41 / 250 1.60 / 500 1.80 / 1k 2.03 / 2k 2.12 / 4k 2.15 / 8k 2.16 s -> bass dies FASTER than treble (bright plate).
R2 FG-480 Halls "Auto Park" (display 3.44 s; list says 4.00 s): first energy 28 ms (built-in predelay), peak 45 ms.
   T30 broadband 4.91 s; 63 Hz 5.42 / 125 5.32 / 250 5.34 / 500 5.33 / 1k 5.20 / 2k 4.70 / 4k 3.92 / 8k 3.13 s -> classic hall, highs roll off.
Both: L/R correlation 0.00 (fully decorrelated), true stereo (left-only impulse gives R at -2.5 dB plate / -0.8 dB hall),
   perfectly linear (-30 dBFS impulse = exactly -24 dB lower), and TIME-VARYING: two identical impulses 12 s apart give
   completely uncorrelated tails, even in the first 100 ms (Fusion-IR modulation; every hit is different).
Displayed "Decay" is not the measured T30 (plate 1.87 shown vs 2.13 measured; hall 3.44 shown vs ~5.3 mid-band).
Units installed (user's list): FG-16X, FG-2000, FG-2016, FG-224, FG-224XL, FG-250, FG-3000, FG-3500, FG-480, FG-6000, FG-QRS.
FG-BM7 not in the list (expansion probably not installed). FG-480 types: Ambiences, Chambers, Generics, Halls, Non-Linears,
Plates, Reverse, Rooms, Spaces, Swept Reverb. FG-480 Rooms: CLA Room AL1 736 ms, L. Wood Room 2.00 s, Lg Chamber 898 ms,
Med. Rm. (CLA) 705 ms, Medium Room 540 ms, Music Club 2.00 s, S. Bright 603 ms, S. Wood Room 692 ms.
Browser quirk: the Type filter stays selected when switching Unit, so the list looks empty until it is cleared (UI behaviour).
The top knobs (Attack, Predelay, Chorus, Width) never move when a patch loads: they are adjusters applied on top of the IR.

R3 FG-480 Rooms "Music Club" (display 1.03 s): first energy 7.9 ms, biggest peak late at 68 ms (a strong reflection cluster).
   T30 broadband 1.05 s, nearly flat: 63 Hz 1.14 ... 2k 1.04, 4k 0.97, 8k 0.83 s. True stereo (left-only -> R at +0.1 dB).
R4 FG-QRS Chambers "Music Studio" (display 1.24 s): starts at once (0.3 ms), peak 41 ms. T30 1.25 s; 63 Hz 1.55 ... 8k 1.01 s.
   NO cross-feed: a left-only impulse gives total silence on the right -> two separate mono reverbs (L->L, R->R),
   still decorrelated (correlation -0.01).
R5 FG-16X Reverse "Rev Init" (display 343 ms): no decay in the usual sense. Builds up in uneven steps over about 170 ms
   (10 ms frames: -15, -31, -11, -25, -9, -20, ... 0 dB at 170 ms), holds about 50 ms, then falls about 70 dB in 250 ms.
   Also no cross-feed (dual mono).
All three: time-varying (identical impulses give uncorrelated tails) and perfectly linear.
Knob defaults (user, non-expanded view readouts): Attack 0, Predelay 0, Chorus 0, Width 0, Decay 0 (Decay knob points straight up =
no change; it's an offset from the IR's own decay). Decay min/max readouts to note during R9/R10.
-> Every R1-R8 render is the raw IR with no adjusters: Auto Park's 28 ms delay is built into the IR.

R6 FG-224 Plates "Vocal Plate" (display 1.46 s): first 7.2 ms, peak 22 ms, T30 1.91 s; fairly flat 2.0-2.25 s to 2k, 4k 1.73, 8k 1.58.
R6b FG-224 Plates "Perc. Plate" (display 1.66 s): first 3.6 ms, peak 15 ms, T30 1.96 s; 2.1-2.2 s to 2k, 4k 1.73, 8k 1.53.
R7 FG-224 Halls "S. Cncrt. Hall A" (display 1.52 s): first 7.5 ms, peak 19 ms, T30 1.98 s; 125-250 Hz 2.70 s down to 8k 1.11 s
   (strong bass-heavy hall tilt).
FG-224 cross-feed: left-only impulse -> R at -5.9 dB (plates), -7.8 dB (hall): less spread than the 480 (-0.8 to -2.5 dB).
BANDWIDTH (spectrum of the first 0.5 s of tail, relative to 500 Hz-2 kHz):
   FG-480 A Plate: 8 kHz -3, 11-14 kHz -4/-5, 18-22 kHz -10 dB (full range).  FG-480 Auto Park: -6 / -8 / -9 / -15 (gentle roll-off).
   FG-224 all three: 8-11 kHz -10/-11, then a brick wall: -45 to -69 dB above 11 kHz. The 224 reverb is band-limited to ~10 kHz
   (the original ran at a low sample rate), while the 480 goes to ~20 kHz. Key character difference to reproduce.

R8 FG-6000 Halls "Cncrt. Piano" (display 1.39 s): first 19.6 ms, peak 47 ms, T30 1.77 s; 63 Hz 1.73 / 125 1.89 / 250 2.02 /
   500 2.01 / 1k 1.75 / 2k 1.58 / 4k 1.44 / 8k 1.26 s. Full stereo spread (left-only -> R at -0.1 dB), correlation -0.08.
   Bandwidth 8k -9 / 11k -12 / 14k -15 / 18-22k -24 dB: full range with a gentle roll-off (between the 480 and the 224).
Summary table also in the My VSTS project, claude/reverb-delay-reference-notes.md (Dec 27 2026).

## Decay adjuster (R9 = min, R10 = max, on A Plate; Dec 27 2026)
Readouts: Decay knob runs 25% (display 468 ms) to 130% (display 2.43 s); default "0" = 100% (1.87 s). Display = base x %.
Measured T30 by octave 63 Hz..8 kHz: R1 1.37 1.41 1.60 1.80 2.03 2.12 2.15 2.16 | R9 0.41 0.45 0.38 0.44 0.47 0.47 0.48 0.47 |
R10 1.65 1.82 2.05 2.42 2.81 2.92 3.01 3.05 s.
-> Not a time stretch: the IR is multiplied by an exponential envelope, which adds the SAME decay rate (dB/s) to every band.
   Rate change: 25% -> about +100 dB/s in every band (tilt flattens: all bands ~0.45 s); 130% -> about -7.4..-8.1 dB/s
   (tilt grows: lows x1.2, highs x1.4). Fits delta(dB/s) = 60/(D*p) - 60/D with D = displayed decay (1.87 s), p = knob fraction.
   Early timing unchanged (first energy 4.4 ms, peak 28.3 ms in all three). Level: total energy -1.8 dB at 25% (first 30 ms
   +3.3 dB: partial loudness compensation), -0.6 dB at 130%.
For our reverb: a decay control that adds a fixed rate across bands keeps the patch's early sound; at short settings it erases
the band tilt, so per-band damping should be a separate control.

## Attack adjuster (R11 = 40, R12 = 150 = max, on A Plate; 0 = default = min = R1)
Level vs R1 in 10 ms frames (dB): R11 -15 -8 -4 -1 then 0; R12 -26 -20 -15 -13 -10 -8 -8 -6 -5 -4 -3 -3 -2 -1 then 0 at 150 ms.
-> Attack = a straight-line AMPLITUDE fade-in over Attack ms (gain t/T): predicted 20log10(t/T) at frame centres gives
   R12 -29.5 -20 -15.6 -12.6 -10.5 -8.7 -7.3 -6.0 -4.9 -4.0 -3.1 -2.3 -1.6 -0.9 -0.3 and R11 -18 -8.5 -4 -1.2. Knob value = ms.
   Tail untouched (T30 2.13 / 2.13 / 2.15 s). No level compensation: total energy -0.5 dB (40), -2.7 dB (150).
   Smoothed peak moves 33 -> 42 -> 135 ms; 50% energy point 102 -> 121 -> 196 ms.

## Predelay, Width, Chorus adjusters (R13-R16 on A Plate)
- Predelay 350 (max): a pure delay of exactly 350 ms (envelope cross-correlation lag 350.0 ms, onset 4.4 -> 354.4 ms),
  no level change. Knob value = ms.
- Width -6 / +6: mid untouched (-0.0 dB), side exactly -6.0 / +6.0 dB. L/R correlation 0.00 -> +0.60 / -0.60.
  No level compensation (total energy -2.0 / +4.0 dB).
- Chorus 100 (max): the reverb is turned down to about 0.75 (-2.5 dB) and a new component about as loud as the original
  reverb is added, almost purely as SIDE (left and right opposite polarity, correlation -0.95), starting a little later
  (10% energy at 41 ms vs 28 ms). Result: mid -2.2 dB, side +3.9 dB, total +1.8 dB. Modulation depth too small to show
  on the sweep with a 8192-point STFT (spread unchanged at 51 Hz).
- Renders of the same patch exported separately line up sample for sample (R15 - R1 = exactly the side change), so the
  time variation is deterministic from playback start; only hits at different times differ.

## Extra patches (Dec 27 2026)
R17 FG-480 Ambiences "Ambient Hall" (1.88 s): first energy 88 ms (a long gap), peak 106 ms; T30 ~2.1-2.2 s flat to 2k, 4k 1.79, 8k 1.48.
    L/R correlation +0.26 (the only 480 patch with clearly correlated sides). Peak +2.4 dBFS.
R18 FG-480 "Auto Park" with Decay 50% (display 1.73 s): T30 2.21 2.30 2.24 2.25 2.26 2.14 2.01 1.76 s.
    Decay rule check (delta = 60/(D p) - 60/D, D 3.44, p 0.503 -> +17.2 dB/s): predicts 2.12 / 2.09 (1k) / 1.65 (8k) s,
    measured 2.21 / 2.26 / 1.76 -> rule holds within about 8% on a hall too.
R19 FG-480 Halls "Large Church" (4.80 s): first 42 ms, biggest peak LATE at 326 ms (slow build-up); T30 5.37 s;
    6.09 5.96 5.90 5.22 4.33 3.32 2.47 1.89 s (very strong bass-to-treble tilt). Peak +5.6 dBFS (hot patch).
R20 FG-480 Halls "Large Hall" (2.49 s): first 36 ms, peak 168 ms (build-up); T30 2.48 s; 2.64 2.79 2.72 2.59 2.38 2.17 1.90 1.64 s.
R21 FG-480 Wild Spaces "Silica Beads" (3.65 s): INVERTED tilt: 1.34 1.39 1.45 1.59 2.10 2.79 3.48 3.88 s (treble outlasts bass).
    Swells for ~200 ms (10 ms frames rise from -34 to 0 dB between 30 and 200 ms); spectral centroid 7-8 kHz (glassy).
R22 FG-3500 Swept Rvrb. "Hi Hat Breath" (76 ms): starts at 2.7 ms, decays ~60 ms (about -55 dB in 100 ms), L/R correlation -0.80
    (sides in opposite polarity); spectral centroid sweeps 6.5 kHz -> 2.1 kHz -> 0.6 kHz over 80 ms (a filter sweeping down
    through the decay; later readings are at -55 dB or below and unreliable).
Big halls build up: the biggest peak arrives 100-330 ms in (Large Hall 168, Large Church 326, Silica Beads 207), unlike plates/rooms.

R23 FG-16X Non-Lin "Medium" (379 ms): a GATED shape. 10 ms frames (dB re peak): rises within 10-20 ms (-52, -14, -9),
    holds near full level for ~200 ms with a gentle slope (0 to -5 dB), then falls about 45 dB between ~230 and ~380 ms
    (~300 dB/s), then a slower residue to -106 dB by 540 ms. Dual mono (left-only impulse: right silent), L/R corr -0.01.
    Full bandwidth (4k -3, 8k -5, 11k -6, 14k -9 dB). Other 16X Non-Lin: Dark Init 325 ms, Long 409, Short 262.
VerbSuite study COMPLETE (23 renders, every adjuster mapped). Capture list checked: units, types, ranges, defaults, all adjusters.
