# Tier 2 EQ / tone capture (Dec 29 2026, screenshots)
Fusion HF Compressor v1.3.3: Input/Output Trim +-12 (0), Threshold +10..-10 dB (0), X-Over 3-20 kHz (6.0), Mix (100%), IN, Auto Gain (off).
Fusion Violet EQ v1.3.3: HPF OFF/30/40/50 Hz; Low freq 30/50/70/90 Hz, Low gain +-9 dB; High freq 8/12/16/20 kHz, High gain +-9 dB;
FAT, IN, Input/Output Trim +-12.
VM AirEQ Air: Air gain -18..+18 with on button; HiCut switch, Freq 20 Hz-30 kHz (1k), Q, Slope 6/12/18/24/36 dB/oct; HQ; In/Out.
VM AirEQ Earth: Earth gain -18..+18 with on button; LoCut switch, Freq 5 Hz-10 kHz (500), Q, Slope 6-36; HQ.
Harrison Mastering EQ: Trim, HPF and LPF with slope menus (6 dB default), RTA, +-4 dB display; bands added on the graph (to confirm).
X-DynEQ v1.2.1: 4 nodes (about 40 Hz, 200 Hz, 2 kHz, 10 kHz), Processing SERIES, View +-20, Phase, Step, FFT, Top Graph IN/OUT,
Focus STEREO, Phase OFF, Input / Output +-36 dB, Scale 100%, HQ.
Harrison Mastering EQ HM1 (Dec 30): no EQ curve in the render at all: flat +6.0 dB at every frequency, zero phase change, delayed by exactly 12000 samples (250 ms, not compensated by FL). The drawn curve did not reach the export. Dropped (low priority).
HM1 redo (tone track, drawn curve from the screenshot): the measured response follows the drawn line: 32 Hz -2.5, 40 -2.3, 80-125 -0.9,
250-400 +2.7..+3.2, 1k -0.7, 1.6-2k +1.4..+1.5, 3.2-4k -3.1..-3.5, 8k+ 0.0 (screenshot peaks ~-2.6 / +3.1 / +1.3 / -3.5). Zero latency,
minimum phase (no pre-ringing: -48 dB; 99.8% of the energy in the first ms). The earlier "+6 dB / 250 ms" was the MOTTO track.
