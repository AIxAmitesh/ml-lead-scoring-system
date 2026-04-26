def extract_features(message):
    msg = message.lower()

    return {
        "length": len(message),
        "has_price": int("price" in msg),
        "has_demo": int("demo" in msg),
        "has_urgent": int("urgent" in msg),
        "has_buy": int("buy" in msg),
        "has_spam_words": int("click" in msg or "earn" in msg or "money" in msg)
    }