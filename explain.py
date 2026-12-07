def explain_upi(amount, unusual_location, new_device, failed_attempts):
    reasons = []

    if amount > 50000:
        reasons.append("Unusually high transaction amount")

    if unusual_location == 1:
        reasons.append("Transaction initiated from a high-risk location")

    if new_device == 1:
        reasons.append("New or unrecognized device used")

    if failed_attempts >= 3:
        reasons.append("Multiple failed authentication attempts")

    if not reasons:
        reasons.append("No abnormal risk indicators detected")

    return reasons


def explain_card(amount):
    reasons = []

    if amount > 100000:
        reasons.append("Extremely high card transaction amount")

    elif amount > 50000:
        reasons.append("High-value transaction detected")

    else:
        reasons.append("Transaction amount within normal range")

    confidence = "High" if amount > 50000 else "Medium"
    return reasons, confidence


def explain_qr(url):
    reasons = []

    if "free" in url or "claim" in url or "verify" in url:
        reasons.append("Suspicious keywords detected in QR URL")

    if url.count("-") >= 3:
        reasons.append("Obfuscated URL pattern detected")

    if not reasons:
        reasons.append("QR source appears trustworthy")

    return reasons
