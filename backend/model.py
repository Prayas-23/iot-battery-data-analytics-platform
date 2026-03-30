def predict_health(temp, voltage):
    """
    Simple rule-based model (upgrade later to ML)
    """

    if temp > 50:
        return "CRITICAL"
    elif voltage < 3.2:
        return "LOW"
    elif 3.2 <= voltage <= 4.2:
        return "NORMAL"
    else:
        return "UNKNOWN"