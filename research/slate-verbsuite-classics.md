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
