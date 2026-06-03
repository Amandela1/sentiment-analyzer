"""
Sentiment Analyzer by Amanuel
==============================
Classifies text as Positive, Negative, or Neutral.

Run: python sentiment_analyzer.py
"""

import re
import random
from typing import Tuple

POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing", "wonderful", "fantastic",
    "love", "happy", "best", "awesome", "beautiful", "brilliant",
    "superb", "perfect", "enjoy", "nice", "positive", "helpful",
    "outstanding", "impressive", "delightful", "recommend", "glad"
}

NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "horrible", "hate", "worst", "poor",
    "disappointing", "sad", "angry", "ugly", "boring", "useless",
    "broken", "frustrating", "annoying", "negative", "problem",
    "dreadful", "pathetic", "mediocre", "fail", "failed"
}

NEGATIONS = {"not", "no", "never", "neither", "nobody", "nothing", "hardly"}


def analyze_sentiment(text: str) -> Tuple[str, float, dict]:
    words = text.lower().split()
    pos_count = 0
    neg_count = 0
    negated = False

    for word in words:
        clean_word = word.strip(".,!?;:'\"")
        if clean_word in NEGATIONS:
            negated = True
            continue
        if clean_word in POSITIVE_WORDS:
            neg_count += 1 if negated else 0
            pos_count += 0 if negated else 1
            negated = False
        elif clean_word in NEGATIVE_WORDS:
            pos_count += 1 if negated else 0
            neg_count += 0 if negated else 1
            negated = False
        else:
            negated = False

    total = pos_count + neg_count
    if total == 0:
        return "Neutral", 0.0, {"positive": pos_count, "negative": neg_count}

    score = (pos_count - neg_count) / total
    label = "Positive" if score > 0.1 else "Negative" if score < -0.1 else "Neutral"
    return label, round(score, 2), {"positive": pos_count, "negative": neg_count}


def main():
    print("=" * 55)
    print("  Sentiment Analyzer — by Amanuel")
    print("=" * 55)

    demos = [
        "This product is amazing and I love it!",
        "The service was terrible and I hate waiting.",
        "I went to the store and bought some things.",
        "Not bad at all, actually pretty good experience.",
    ]

    for text in demos:
        label, score, details = analyze_sentiment(text)
        emoji = {"Positive": "😊", "Negative": "😞", "Neutral": "😐"}[label]
        print(f"\nText: \"{text}\"")
        print(f"Result: {emoji} {label} (score: {score})")

    print("\n--- Try your own! (type 'quit' to exit) ---")
    while True:
        user_text = input("\nEnter text: ").strip()
        if user_text.lower() in ("quit", "exit"):
            break
        if user_text:
            label, score, details = analyze_sentiment(user_text)
            emoji = {"Positive": "😊", "Negative": "😞", "Neutral": "😐"}[label]
            print(f"Result: {emoji} {label} (score: {score})")


if __name__ == "__main__":
    main()
