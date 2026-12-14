
import json
import joblib

from pathlib import Path
from functools import lru_cache

from core.context_analyzer import analyze_context
from core.url_analyzer import analyze_message_urls
from core.risk_rules import evaluate_risk_rules
from core.privacy import mask_sensitive_data


BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "scam_model_v6.pkl"
CONFIG_PATH = BASE_DIR / "scam_config_v6.json"

WEIGHTS = {
    "ml": 0.70,
    "url": 0.15,
    "context": 0.10,
    "rules": 0.05
}


@lru_cache(maxsize=1)
def load_model():

    model = joblib.load(MODEL_PATH)

    with open(CONFIG_PATH, encoding="utf-8") as file:
        config = json.load(file)

    return model, config


def get_risk_level(score):

    if score >= 80:
        return "Rất cao"

    if score >= 60:
        return "Cao"

    if score >= 40:
        return "Trung bình"

    return "Thấp"


def get_recommendation(level):

    recommendations = {
        "Rất cao": [
            "Không thực hiện yêu cầu trong tin nhắn.",
            "Không cung cấp thông tin cá nhân.",
            "Xác minh qua kênh chính thức."
        ],

        "Cao": [
            "Cần thận trọng với nội dung tin nhắn.",
            "Không truy cập liên kết chưa xác minh.",
            "Kiểm tra lại danh tính người gửi."
        ],

        "Trung bình": [
            "Kiểm tra thêm nguồn gốc tin nhắn.",
            "Không vội thực hiện giao dịch."
        ],

        "Thấp": [
            "Điểm rủi ro hiện tại thấp.",
            "Kết quả không đảm bảo tin nhắn an toàn.",
            "Vẫn cần xác minh yêu cầu tài chính."
        ]
    }

    return recommendations[level]


def analyze_hybrid_risk(message):

    if not isinstance(message, str) or not message.strip():

        return {
            "status": "invalid_input",
            "hybrid_score": None,
            "risk_level": None
        }

    message = message.strip()

    # Phan tich URL cuc bo truoc khi che du lieu
    url_result = analyze_message_urls(message)

    # Bao ve du lieu truoc khi dua vao mo hinh
    safe_message = mask_sensitive_data(message)

    model, config = load_model()

    positive_index = list(model.classes_).index(1)

    probability = float(
        model.predict_proba(
            [safe_message]
        )[0][positive_index]
    )

    threshold = config.get("threshold", 0.5)

    ml_score = probability * 100

    # Phan tich noi dung da xu ly
    context_result = analyze_context(safe_message)

    # Tai su dung ket qua URL ban dau
    rule_result = evaluate_risk_rules(
        safe_message,
        url_details=url_result
    )

    context_score = float(
        context_result["context_score"]
    )

    valid_url_scores = [
        float(item["risk_score"])
        for item in url_result
        if item["risk_score"] is not None
    ]

    url_score = max(
        valid_url_scores,
        default=0.0
    )

    invalid_url_count = sum(
        item["risk_score"] is None
        for item in url_result
    )

    rule_score = float(
        rule_result["rule_score"]
    )

    # Tinh diem tong hop tai mot noi duy nhat
    hybrid_score = (
        ml_score * WEIGHTS["ml"]
        + url_score * WEIGHTS["url"]
        + context_score * WEIGHTS["context"]
        + rule_score * WEIGHTS["rules"]
    )

    hybrid_score = round(
        max(0, min(100, hybrid_score)),
        2
    )

    level = get_risk_level(hybrid_score)

    recommendations = get_recommendation(level)

    if invalid_url_count > 0:

        recommendations.append(
            "Có đường dẫn không thể đánh giá. "
            "Không nên truy cập khi chưa xác minh."
        )

    # Khong tra ve ten mien goc trong ket qua
    safe_url_details = [
        {
            "risk_score": item["risk_score"],
            "risk_level": item["risk_level"],
            "reasons": item["reasons"]
        }
        for item in url_result
    ]

    return {
        "status": "success",
        "engine_version": "V6",

        "hybrid_score": hybrid_score,
        "risk_level": level,

        "component_scores": {
            "ml": round(ml_score, 2),
            "url": round(url_score, 2),
            "context": round(context_score, 2),
            "rules": round(rule_score, 2)
        },

        "weights": WEIGHTS.copy(),

        "ml_prediction": int(
            probability >= threshold
        ),

        "ml_threshold": threshold,

        "context_details": context_result,
        "url_details": safe_url_details,
        "rule_details": rule_result,

        "url_count": len(url_result),
        "invalid_url_count": invalid_url_count,

        "safe_message": safe_message,

        "privacy_processed": (
            safe_message != message
        ),

        "recommendations": recommendations,

        "experimental": True
    }


if __name__ == "__main__":

    samples = [
        "Hôm nay bạn có đi học không?",
        "Mình đã nhận được tiền ăn rồi.",
        "Không chia sẻ mã OTP với người khác.",
        "Tình huống yêu cầu tiết lộ mã xác thực.",
        "Thông báo trúng thưởng giả mạo.",
        "Ngân hàng cảnh báo tin nhắn giả mạo.",
        "Đường dẫn minh họa: https://example.com",
        "",
        "Email thử nghiệm: demo@example.com"
    ]

    print("===== HYBRID RISK ENGINE V6 =====")

    for i, message in enumerate(samples, 1):

        result = analyze_hybrid_risk(message)

        print(f"\nTest {i}:")
        print("Status:", result["status"])

        if result["status"] == "success":

            print(
                "Safe message:",
                result["safe_message"]
            )

            print(
                "Risk score:",
                result["hybrid_score"]
            )

            print(
                "Risk level:",
                result["risk_level"]
            )

            print(
                "Components:",
                result["component_scores"]
            )

            print(
                "URL count:",
                result["url_count"]
            )

            print(
                "Rule count:",
                result["rule_details"]["rule_count"]
            )

            print(
                "Privacy processed:",
                result["privacy_processed"]
            )

    print("\nHOAN THANH!")
