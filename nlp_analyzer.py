# nlp_analyzer.py

# List of words that are commonly used in scam/vishing calls
RISK_WORDS = [
    "otp",
    "password",
    "account blocked",
    "urgent",
    "verify",
    "bank",
    "support",
    "credit card",
    "account number"
]

def text_risk(text):
    """
    Counts how many risky words are present in the text.
    Returns a simple risk score.
    """
    score = 0
    text = text.lower()  # make lowercase for matching

    for word in RISK_WORDS:
        if word in text:
            score += 1

    return score
