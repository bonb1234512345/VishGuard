# voice_analyzer.py
import librosa
import numpy as np

def voice_risk(audio_file):
    """
    Analyze audio features for urgency / suspicious call behavior
    Returns a simple score
    """
    # Load audio
    y, sr = librosa.load(audio_file, sr=16000)

    # 1️⃣ Energy (loudness)
    energy = np.mean(librosa.feature.rms(y=y))
    
    # 2️⃣ Pitch (high pitch can indicate urgency)
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitches = pitches[magnitudes > np.median(magnitudes)]
    if len(pitches) > 0:
        pitch_mean = np.mean(pitches)
    else:
        pitch_mean = 0

    # 3️⃣ Speech rate (words per second approx)
    duration = librosa.get_duration(y=y, sr=sr)
    speech_rate = len(y) / sr / duration  # rough estimate

    # Calculate a simple risk score
    score = 0
    if energy > 0.02:      # loud voice adds risk
        score += 2
    if pitch_mean > 180:   # high pitch adds risk
        score += 2
    if speech_rate > 15000: # very fast speech adds risk
        score += 1

    return score
