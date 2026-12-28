# SSL Native X-Phase v6.10 - study for the Phase Alignment Fixer (#6)
Started Dec 28 2026. Test file: Tone test signal.wav (impulse + sweeps; the tool is linear).
## Controls (screenshots)
Frequency 20 Hz - 20480 Hz (default 500 Hz); Q 0.01 - 100 (default 1.30); SECOND ORDER (on by default); polarity (circle-slash);
ALLPASS on/off (on). Delay knob with -- - + ++ step buttons, DELAY on/off (off by default), value shown in sec / ms / samples /
m / ft (1000 ms = 48000 samples = 343.2 m = 1125 ft; range 0 - 96000 samples = 2 s at 48 kHz). No hover readout on delay.
LEFT / LINK / RIGHT: settings are per channel; Link ties them. Input and Output gain -42..0 dB. Power button, A/B, presets.
The display draws phase from -180..+180: at default it runs 0 -> -180 just below 500 Hz, flips to +180 and returns to 0 above
(a 360-degree second-order rotation centred on the frequency). Q 0.01 = phase step almost like a full 180-degree flip at the
frequency; Q 100 = a needle-thin rotation.

## X1-X6 results (Dec 28 2026; impulse responses from Tone test signal.wav)
- Magnitude flat within 0.07 dB everywhere; zero latency (impulse at sample 0).
- SECOND ORDER = exactly the RBJ cookbook 2nd-order allpass with f0 = Frequency and Q = Q:
  b = [1-a, -2cos w, 1+a], a = [1+a, -2cos w, 1-a], a = sin(w)/(2Q). Measured phase matched the model to the degree at
  15 frequencies for 500 Hz/Q1.3, 100 Hz/Q1.3, 100 Hz/Q100, 1 kHz/Q1.3, and 100 Hz/Q0.01 (X4 file did arrive and matches Q 0.01).
- SECOND ORDER off = a 1st-order allpass centred on Frequency (90 degrees there) but with inverted polarity: phase runs from
  +180 at DC through +90 at f0 to 0 at Nyquist (the standard first-order allpass runs 0 -> -180; X-Phase's = minus it).
- So a "Frequency" is the 180-degree point (2nd order) or 90-degree point (1st order); Q is the standard filter Q.
- Delay is whole samples only, no interpolation: X7a (display 2 samples) = exactly 2 samples, a clean single 1.0 at sample 2;
  X7b (display "1 ms / 48 samples") = exactly 49 samples, so the readout can be one sample off. Magnitude untouched.
  Our fixer needs sub-sample (fractional) delay to follow lags like Shade's +-0.5 ms sweep, which X-Phase can't do.
- X8 polarity: the default allpass curve plus exactly 180 degrees on both sides (first sample -0.951).
- X9 Link off, right Allpass off: left = default 500 Hz / Q 1.3 curve; right = bit-exact pass-through (phase 0, first sample 1.000).
X-Phase study COMPLETE. Summary also in the My VSTS project, claude/phase-fixer-notes.md.
