import re
import ipaddress
from urllib.parse import urlsplit


def extract_urls(text):
    pattern = (
        r"(?i)(?:https?://|www\.)[^\s<>\"']+"
        r"|(?<![\w@/.:])"
        r"(?:[a-z0-9-]+\.)+"
        r"[a-z]{2,63}\b"
        r"(?:/[^\s<>\"']*)?"
    )

    urls = re.findall(pattern, str(text))

    return list(dict.fromkeys(
        url.rstrip(".,;!?)")
        for url in urls
    ))


def invalid_result():
    return {
        "domain": "",
        "risk_score": None,
        "risk_level": "Không xác định",
        "reasons": [
            "Đường dẫn không hợp lệ hoặc không được hỗ trợ"
        ]
    }


def analyze_url(url):
    reasons = []
    score = 0

    if not isinstance(url, str):
        return invalid_result()

    url = url.strip()

    if not url or any(c.isspace() for c in url):
        return invalid_result()

    if "\\" in url:
        return invalid_result()

    if "://" not in url:
        url = "http://" + url

    try:
        parsed = urlsplit(url)

        if parsed.scheme not in ("http", "https"):
            return invalid_result()

        domain = parsed.hostname or ""

        if not domain:
            return invalid_result()

        port = parsed.port

        try:
            ipaddress.ip_address(domain)
            is_ip = True

        except ValueError:
            is_ip = False

        if not is_ip:
            domain = domain.encode("idna").decode("ascii")

            labels = domain.rstrip(".").split(".")

            if len(labels) < 2:
                return invalid_result()

            for label in labels:
                if not re.fullmatch(
                    r"[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?",
                    label
                ):
                    return invalid_result()

    except (ValueError, UnicodeError):
        return invalid_result()

    if parsed.scheme != "https":
        score += 10
        reasons.append("Không sử dụng HTTPS")

    if is_ip:
        score += 25
        reasons.append(
            "Sử dụng địa chỉ IP thay cho tên miền"
        )

    if parsed.username is not None:
        score += 25
        reasons.append(
            "Có thông tin người dùng trong URL"
        )

    if len(url) > 150:
        score += 10
        reasons.append(
            "Đường dẫn dài bất thường"
        )

    if "xn--" in domain:
        score += 15
        reasons.append(
            "Tên miền sử dụng mã hóa Punycode"
        )

    if domain.count("-") >= 3:
        score += 10
        reasons.append(
            "Tên miền chứa nhiều dấu gạch ngang"
        )

    if domain.count(".") >= 4:
        score += 10
        reasons.append(
            "Tên miền có nhiều cấp"
        )

    if port not in (None, 80, 443):
        score += 10
        reasons.append(
            "Sử dụng cổng kết nối không phổ biến"
        )

    score = min(score, 100)

    if score >= 50:
        level = "Cao"

    elif score >= 25:
        level = "Trung bình"

    else:
        level = "Thấp"

    return {
        "domain": domain,
        "risk_score": score,
        "risk_level": level,
        "reasons": reasons
    }


def analyze_message_urls(message):
    urls = extract_urls(message)

    return [
        analyze_url(url)
        for url in urls
    ]