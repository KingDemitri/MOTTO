# SSL Native X-ValveComp v6.9.2 - study (Warmth plugin, MOTTO, compressors)
Dec 29 2026. Test file: MOTTO test signal.wav. Files VC1..
Controls (screenshot + user defaults): Ratio 1-30 (5.00:1), Knee 0-24 dB (12.0), Threshold -36..0 (0), Attack 0-100 ms (12.0),
Release 1-1200 ms (100.0), Hold 0-1000 ms (0.0), Mix dry..wet (100%), VALVE IN (on), PEAK (off), AUTO GAIN (on), sidechain S/CHAIN IN,
LISTEN, Low Cut 20-1000 Hz (20), High Cut 1k-20k (20k), Input / Output gain -42..0 (0). Display: transfer curve, GR and makeup meters.
## Results VC1-VC12 (Dec 29 2026). Zero latency. (XS*_1 re-uploads are identical to the XS renders.)
- Valve stage: +3.0 dB and odd harmonics only (1 kHz H3 -82 / -49 / -26 dB at -36 / -12 / 0 dBFS; no H2). It sits AFTER the compressor
  (with compression on, H3 at -12 dBFS drops to -61 because less level reaches it). Valve off + threshold 0 = transparent.
- Compression (threshold -24, ratio 5, knee 12, valve off): gain -0.3 / -2.8 / -7.3 / -12.1 / -16.9 dB at -24 / -18 / -12 / -6 / 0 dBFS
  (about 4.8 dB less per 6 dB: 5:1, a little short of the full 19.2 dB at 0 dBFS). Ratio 30: -20.5 at 0 dBFS. Knee 0 vs 12: under 0.3 dB difference.
- Timing (attack 12 ms, release 100 ms): on a -50 -> -10 dBFS jump the cut builds over ~30-40 ms (10 ms frames -1 -4 -7 -8 -9) and
  recovers in ~120 ms. Attack 0 / release 1 ms: instant both ways. Hold 1000 ms: the cut stays fully in place for the whole 1 s+ window.
- Peak detection: about 1.5 dB more reduction than the default (RMS-style) detector.
- Auto Gain: a fixed +4.8 dB at these settings (static, not dynamic).
- Low Cut 1000 Hz (S/CHAIN IN off): no effect at all -> the cut filters only shape the sidechain, and seem to need S/CHAIN IN.
- Mix ~50: parallel blend (gain at 0 dBFS -4.4 dB instead of -14).
X-ValveComp study done.
