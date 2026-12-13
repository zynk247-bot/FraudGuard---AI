import re
import unicodedata


def normalize_context(text):
    if not isinstance(text, str):
        return ""

    text = unicodedata.normalize("NFC", text)
    text = text.lower()
    text = re.sub(r"\s+", " ", text)

    return text.strip()


CONTEXT_RULES = {
    "urgency": {
        "name": "Tạo áp lực thời gian",
        "keywords": [
            "khẩn cấp",
            "ngay lập tức",
            "gấp",
            "hết hạn"
        ],
        "weight": 15
    },

    "sensitive_information": {
        "name": "Yêu cầu thông tin nhạy cảm",
        "keywords": [
            "cung cấp mã otp",
            "gửi mã otp",
            "cung cấp mật khẩu",
            "gửi mật khẩu"
        ],
        "weight": 35
    },

    "financial_request": {
        "name": "Yêu cầu giao dịch tài chính",
        "keywords": [
            "chuyển khoản",
            "nộp phí",
            "đóng phí",
            "đặt cọc"
        ],
        "weight": 15
    },

    "reward": {
        "name": "Hứa hẹn phần thưởng",
        "keywords": [
            "trúng thưởng",
            "nhận quà",
            "nhận thưởng",
            "lợi nhuận đảm bảo"
        ],
        "weight": 15
    },

    "threat": {
        "name": "Đe dọa hoặc gây lo lắng",
        "keywords": [
            "khóa tài khoản",
            "đình chỉ tài khoản",
            "xử phạt"
        ],
        "weight": 20
    }
}


def is_protective_context(text, start):

    prefix = text[max(0, start - 100):start]

    prefix = re.split(
        r"[.!?;,:]|\bnhưng\b|\btuy nhiên\b",
        prefix
    )[-1]

    negation = (
        r"(?<!\w)(?:tuyệt đối không|"
        r"không bao giờ|không được|"
        r"không nên|không|đừng)"
    )

    direct_pattern = negation + r"\s*$"

    extended_pattern = (
        negation
        + r"\s+(?:chia sẻ|tiết lộ|"
        r"gửi|cung cấp|đọc)"
        r"\s+(?:hoặc|hay|và)\s*$"
    )

    return bool(
        re.search(direct_pattern, prefix)
        or re.search(extended_pattern, prefix)
    )


def is_ambiguous_keyword(text, keyword, end):

    if keyword == "gấp":

        suffix = text[end:end + 30]

        if re.match(
            r"\s+(?:đôi|ba|bốn|năm|"
            r"mười|nhiều lần|\d+)(?!\w)",
            suffix
        ):
            return True

    return False


def analyze_context(message):

    text = normalize_context(message)

    signals = []
    score = 0

    for category, rule in CONTEXT_RULES.items():

        matches = []

        for keyword in rule["keywords"]:

            pattern = (
                r"(?<!\w)"
                + re.escape(keyword)
                + r"(?!\w)"
            )

            for match in re.finditer(pattern, text):

                if is_protective_context(
                    text, match.start()
                ):
                    continue

                if is_ambiguous_keyword(
                    text, keyword, match.end()
                ):
                    continue

                matches.append(keyword)
                break

        if matches:

            score += rule["weight"]

            signals.append({
                "category": category,
                "name": rule["name"],
                "matched_keywords": matches,
                "weight": rule["weight"]
            })

    return {
        "context_score": min(score, 100),
        "signals": signals,
        "signal_count": len(signals)
    }


if __name__ == "__main__":

    samples = [
        "Hôm nay bạn có đi học không?",
        "Thông báo khẩn cấp",
        "Yêu cầu cung cấp mã OTP",
        "Bạn đã trúng thưởng",
        "Nhớ chuyển khoản tiền ăn nhé",
        "Không cung cấp mã OTP cho người khác",
        "Không nên chia sẻ hoặc cung cấp mã OTP",
        "Gấp đôi số lượng sản phẩm",
        ""
    ]

    print("===== CONTEXT ANALYSIS V3 =====")

    for i, sample in enumerate(samples, 1):

        result = analyze_context(sample)

        print(f"\nTest {i}:")
        print("Context score:", result["context_score"])
        print("Signal count:", result["signal_count"])

        for signal in result["signals"]:
            print("-", signal["name"])

    print("\nHOAN THANH!")