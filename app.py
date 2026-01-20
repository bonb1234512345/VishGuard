from fastapi import FastAPI, File, UploadFile
from speech_to_text import transcribe
from nlp_analyzer import text_risk
from voice_analyzer import voice_risk

app = FastAPI(title="VishGuard - Vishing Call Analyzer")

@app.post("/analyze-audio/")
async def analyze_audio(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    file_location = f"temp_{file.filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())
    
    # Step 1: Transcribe
    text = transcribe(file_location)

    # Step 2: Text risk
    text_score = text_risk(text)

    # Step 3: Voice risk
    voice_score = voice_risk(file_location)

    # Step 4: Final risk
    final_score = text_score + voice_score
    if final_score >= 5:
        final_risk = "HIGH RISK"
    elif final_score >= 3:
        final_risk = "MEDIUM RISK"
    else:
        final_risk = "LOW RISK"

    # Return JSON response
    return {
        "transcribed_text": text,
        "text_risk_score": text_score,
        "voice_risk_score": voice_score,
        "final_risk_score": final_score,
        "final_risk_level": final_risk
    }
