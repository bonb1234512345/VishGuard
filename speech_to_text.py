from vosk import Model, KaldiRecognizer
import wave
import json

def transcribe(audio_file):
    wf = wave.open(audio_file, "rb")

    model = Model("vosk-model-small-en-us-0.15")
    rec = KaldiRecognizer(model, wf.getframerate())

    text = ""

    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break

        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text += result.get("text", "") + " "

    final = json.loads(rec.FinalResult())
    text += final.get("text", "")

    return text
