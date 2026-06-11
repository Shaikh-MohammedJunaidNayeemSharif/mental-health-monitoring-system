from transformers import pipeline
import re

print("Loading emotion classifier model... (first run may take a minute to download)")

# Using a pre-trained emotion classifier from Hugging Face
# Model: bhadresh-savani/distilbert-base-uncased-emotion
# Classifies into: sadness, joy, love, anger, fear, surprise
try:
    emotion_classifier = pipeline(
        "text-classification",
        model="bhadresh-savani/distilbert-base-uncased-emotion",
        top_k=None
    )
    print("Model loaded successfully!")
except Exception as e:
    print(f"Warning: Could not load model: {e}")
    print("Using fallback keyword-based classifier.")
    emotion_classifier = None


# ── Mental Health Keywords ──
SEVERE_KEYWORDS = [
    'suicide', 'suicidal', 'kill myself', 'end my life', 'want to die',
    'worthless', 'hopeless', 'no reason to live', 'better off dead',
    'can\'t go on', 'can\'t take it anymore', 'self harm', 'cutting myself'
]
DEPRESSION_KEYWORDS = [
    'depressed', 'depression', 'empty', 'numb', 'lost interest',
    'no energy', 'can\'t sleep', 'cry all the time', 'nothing matters',
    'pointless', 'exhausted', 'overwhelmed', 'broken'
]
ANXIETY_KEYWORDS = [
    'anxious', 'anxiety', 'panic', 'worried', 'nervous', 'stress',
    'stressed', 'cant breathe', 'heart racing', 'overthinking',
    'scared', 'afraid', 'restless', 'tense'
]


def keyword_check(text):
    """Check for mental health keywords and return boosted class if found."""
    text_lower = text.lower()
    for kw in SEVERE_KEYWORDS:
        if kw in text_lower:
            return 'Severe Distress', 0.92
    for kw in DEPRESSION_KEYWORDS:
        if kw in text_lower:
            return 'Moderate Depression', 0.85
    for kw in ANXIETY_KEYWORDS:
        if kw in text_lower:
            return 'Mild Anxiety', 0.80
    return None, None


def map_emotion_to_mental_health(emotion_scores):
    """
    Map Hugging Face emotion labels to mental health categories.
    
    HuggingFace model outputs: sadness, joy, love, anger, fear, surprise
    Our categories: Normal, Mild Anxiety, Moderate Depression, Severe Distress
    """
    # Build a score dict
    scores = {item['label']: item['score'] for item in emotion_scores}

    sadness = scores.get('sadness', 0)
    joy     = scores.get('joy', 0)
    love    = scores.get('love', 0)
    anger   = scores.get('anger', 0)
    fear    = scores.get('fear', 0)
    surprise= scores.get('surprise', 0)

    # Map to our 4 mental health categories
    mh_scores = {
        'Normal':              (joy * 0.6 + love * 0.3 + surprise * 0.1),
        'Mild Anxiety':        (fear * 0.7 + surprise * 0.2 + anger * 0.1),
        'Moderate Depression': (sadness * 0.5 + anger * 0.3 + fear * 0.2),
        'Severe Distress':     (sadness * 0.8 + anger * 0.2),
    }

    # Normalize scores to sum to 1
    total = sum(mh_scores.values())
    if total > 0:
        mh_scores = {k: v / total for k, v in mh_scores.items()}

    # Get predicted class
    predicted = max(mh_scores, key=mh_scores.get)
    confidence = mh_scores[predicted]

    return predicted, confidence, mh_scores


def fallback_classifier(text):
    """Simple keyword + rule based fallback if model fails to load."""
    text_lower = text.lower()

    severe_words   = ['suicide', 'kill myself', 'want to die', 'hopeless', 'worthless', 'end my life']
    depress_words  = ['depressed', 'empty', 'numb', 'exhausted', 'no energy', 'crying', 'broken']
    anxiety_words  = ['anxious', 'panic', 'nervous', 'stress', 'worried', 'scared', 'overthinking']
    positive_words = ['happy', 'good', 'great', 'fine', 'okay', 'wonderful', 'excited', 'grateful']

    severe_count   = sum(1 for w in severe_words if w in text_lower)
    depress_count  = sum(1 for w in depress_words if w in text_lower)
    anxiety_count  = sum(1 for w in anxiety_words if w in text_lower)
    positive_count = sum(1 for w in positive_words if w in text_lower)

    if severe_count > 0:
        pred, conf = 'Severe Distress', min(0.7 + severe_count * 0.05, 0.95)
    elif depress_count > anxiety_count:
        pred, conf = 'Moderate Depression', min(0.6 + depress_count * 0.05, 0.90)
    elif anxiety_count > 0:
        pred, conf = 'Mild Anxiety', min(0.6 + anxiety_count * 0.05, 0.88)
    else:
        pred, conf = 'Normal', min(0.6 + positive_count * 0.05, 0.90)

    scores = {
        'Normal': conf if pred == 'Normal' else max(0.05, positive_count * 0.1),
        'Mild Anxiety': conf if pred == 'Mild Anxiety' else max(0.05, anxiety_count * 0.1),
        'Moderate Depression': conf if pred == 'Moderate Depression' else max(0.05, depress_count * 0.1),
        'Severe Distress': conf if pred == 'Severe Distress' else max(0.02, severe_count * 0.05),
    }
    total = sum(scores.values())
    scores = {k: v / total for k, v in scores.items()}
    return pred, conf, scores


def classify_text(text):
    """
    Main classification function.
    Returns: (predicted_class, confidence, all_scores)
    """
    # First check for severe keywords (safety first)
    kw_class, kw_conf = keyword_check(text)

    if emotion_classifier is not None:
        try:
            # Get emotion scores from model
            results = emotion_classifier(text[:512])  # BERT max 512 tokens
            emotion_scores = results[0] if isinstance(results[0], list) else results

            predicted, confidence, mh_scores = map_emotion_to_mental_health(emotion_scores)

            # Override with keyword detection if severe keywords found
            if kw_class == 'Severe Distress':
                predicted = 'Severe Distress'
                confidence = max(confidence, kw_conf)
                mh_scores['Severe Distress'] = max(mh_scores['Severe Distress'], 0.85)

            return predicted, confidence, mh_scores

        except Exception as e:
            print(f"Model inference error: {e}. Using fallback.")
            return fallback_classifier(text)
    else:
        if kw_class:
            scores = {'Normal': 0.05, 'Mild Anxiety': 0.05, 'Moderate Depression': 0.05, 'Severe Distress': 0.05}
            scores[kw_class] = kw_conf
            total = sum(scores.values())
            scores = {k: v/total for k, v in scores.items()}
            return kw_class, kw_conf, scores
        return fallback_classifier(text)
