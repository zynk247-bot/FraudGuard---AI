import re
import unicodedata


def normalize_text(text):
    if text is None:
        return ""

    text = unicodedata.normalize("NFC", str(text))
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def mask_sensitive_data(text):
    text = normalize_text(text)

    # Che ma OTP va ma xac minh
    text = re.sub(
        r"(?i)(\b(?:otp|mã xác minh|mã xác thực)"
        r"(?:\s+của\s+bạn)?"
        r"(?:\s+là)?\s*[:=]?\s*)(\d{4,8})\b",
        r"\1[OTP]",
        text
    )

    # Che email
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL]",
        text
    )

    # Che URL va token trong URL
    text = re.sub(
        r"(?i)(?:https?://|www\.)[^\s]+",
        "[URL]",
        text
    )

    # Che so dien thoai co khoang trang,
    # dau cham hoac dau gach ngang
    text = re.sub(
        r"(?<!\w)(?:\+84|84|0)[ .-]?"
        r"[35789](?:[ .-]?\d){8}(?!\d)",
        "[PHONE]",
        text
    )

    # Che so tai khoan, CCCD
    # va cac chuoi so nhay cam
    text = re.sub(
        r"(?<!\d)\d{9,19}(?!\d)",
        "[SENSITIVE_NUMBER]",
        text
    )

    return text