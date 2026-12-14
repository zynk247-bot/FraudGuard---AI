
from core.context_analyzer import analyze_context
from core.url_analyzer import analyze_message_urls


def evaluate_risk_rules(message, url_details=None):

    context = analyze_context(message)

    urls = (
        analyze_message_urls(message)
        if url_details is None
        else url_details
    )

    categories = {
        signal["category"]
        for signal in context["signals"]
    }

    valid_scores = [
        url["risk_score"]
        for url in urls
        if url["risk_score"] is not None
    ]

    url_score = max(valid_scores, default=0)

    triggered_rules = []

    def add_rule(rule_id, description, weight):

        triggered_rules.append({
            "rule_id": rule_id,
            "description": description,
            "weight": weight
        })

    if {
        "urgency",
        "sensitive_information"
    }.issubset(categories):

        add_rule(
            "R01",
            "Yêu cầu thông tin nhạy cảm "
            "kèm áp lực thời gian",
            30
        )

    if {
        "urgency",
        "financial_request"
    }.issubset(categories):

        add_rule(
            "R02",
            "Yêu cầu giao dịch tài chính "
            "kèm áp lực thời gian",
            20
        )

    if {
        "threat",
        "financial_request"
    }.issubset(categories):

        add_rule(
            "R03",
            "Đe dọa kết hợp yêu cầu giao dịch",
            25
        )

    if {
        "reward",
        "financial_request"
    }.issubset(categories):

        add_rule(
            "R04",
            "Hứa hẹn phần thưởng "
            "kèm yêu cầu thanh toán",
            25
        )

    if (
        "sensitive_information" in categories
        and url_score >= 25
    ):

        add_rule(
            "R05",
            "Yêu cầu thông tin nhạy cảm "
            "kèm đường dẫn bất thường",
            30
        )

    if (
        "financial_request" in categories
        and url_score >= 25
    ):

        add_rule(
            "R06",
            "Yêu cầu giao dịch "
            "kèm đường dẫn bất thường",
            20
        )

    rule_score = min(
        sum(
            rule["weight"]
            for rule in triggered_rules
        ),
        100
    )

    return {
        "rule_score": rule_score,
        "triggered_rules": triggered_rules,
        "rule_count": len(triggered_rules)
    }


if __name__ == "__main__":

    samples = [
        "Hôm nay bạn có đi học không?",
        "Thông báo khẩn cấp, yêu cầu chuyển khoản",
        "Khẩn cấp, yêu cầu cung cấp mã OTP",
        "Khóa tài khoản, yêu cầu nộp phí",
        "Trúng thưởng, yêu cầu đóng phí",
        "Không cung cấp mã OTP cho người khác",
        ""
    ]

    expected_scores = [
        0, 20, 30, 25, 25, 0, 0
    ]

    passed = 0

    print("===== RISK RULES V2 =====")

    for i, sample in enumerate(samples, 1):

        result = evaluate_risk_rules(sample)

        actual = result["rule_score"]
        expected = expected_scores[i - 1]

        success = actual == expected

        if success:
            passed += 1

        print(f"\nTest {i}:")
        print("Rule score:", actual)
        print("Expected:", expected)
        print("Rule count:", result["rule_count"])
        print("Status:", "PASS" if success else "FAIL")

        for rule in result["triggered_rules"]:

            print(
                rule["rule_id"],
                "-",
                rule["description"]
            )

    print("\n=========================")
    print(f"PASSED: {passed}/{len(samples)}")
    print("=========================")
