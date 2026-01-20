from speech_to_text import transcribe
from nlp_analyzer import text_risk
from voice_analyzer import voice_risk

# Step 1: Transcribe audio
text = transcribe("test.wav.wav")  # or "test.wav" if you rename file
print("TRANSCRIBED TEXT:")
print(text)

# Step 2: Text risk
text_score = text_risk(text)
print("TEXT RISK SCORE:", text_score)

# Step 3: Voice risk
voice_score = voice_risk("test.wav.wav")  # or "test.wav"
print("VOICE RISK SCORE:", voice_score)

# Step 4: Combine text and voice scores for final risk
final_score = text_score + voice_score

# Decide final risk level
if final_score >= 5:
    final_risk = "HIGH RISK"
elif final_score >= 3:
    final_risk = "MEDIUM RISK"
else:
    final_risk = "LOW RISK"

print("FINAL RISK SCORE:", final_score)
print("FINAL RISK LEVEL:", final_risk)
