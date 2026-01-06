"""Audio parameter definitions and constants."""

# Sample rate options (Hz)
SAMPLE_RATES = [8000, 16000, 22050, 44100, 48000, 96000]

# Bit depth options
BIT_DEPTHS = [16, 24, 32]

# Input gain range (dB)
INPUT_GAIN_MIN = -12
INPUT_GAIN_MAX = 30
INPUT_GAIN_DEFAULT = 0

# Output volume range (dB)
OUTPUT_VOLUME_MIN = -60
OUTPUT_VOLUME_MAX = 6
OUTPUT_VOLUME_DEFAULT = -6

# EQ band frequencies (Hz)
EQ_FREQUENCIES = [60, 250, 1000, 4000, 12000]

# EQ gain range (dB)
EQ_GAIN_MIN = -12
EQ_GAIN_MAX = 12
EQ_GAIN_DEFAULT = 0

