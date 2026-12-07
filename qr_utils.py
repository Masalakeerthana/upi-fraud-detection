SAFE_DOMAINS = [
    "google.com",
    "pay.google",
    "upi",
    "paytm",
    "phonepe",
    "amazon",
    "sbi",
    "icici",
    "hdfc"
]


def is_trusted_domain(url: str) -> bool:
    """
    Checks whether the QR URL belongs to a trusted payment domain
    """
    url = url.lower()
    return any(domain in url for domain in SAFE_DOMAINS)
