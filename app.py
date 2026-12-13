import streamlit as st
import pandas as pd
import altair as alt

from core.hybrid_risk_engine import analyze_hybrid_risk
from core.privacy import mask_sensitive_data
from core.url_analyzer import analyze_message_urls


st.set_page_config(
    page_title="FraudGuard AI",
    page_icon="🛡️",
    layout="wide"
)


# =========================
# GIAO DIEN
# =========================

st.markdown("""
<style>

.stApp {
    background-color: #081426;
}

[data-testid="stSidebar"] {
    background-color: #0D1D33;
}

h1, h2, h3 {
    color: #00D4FF !important;
}

[data-testid="stMetric"] {
    background-color: #10243B;
    border: 1px solid #244762;
    padding: 20px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #00D4FF;
}

.stButton > button {
    background-color: #00D4FF;
    color: #081426;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    min-height: 48px;
    width: 100%;
}

.hero {
    background: linear-gradient(
        120deg, #10243B, #123E55
    );
    padding: 35px;
    border: 1px solid #24546B;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero-title {
    color: #00D4FF;
    font-size: 42px;
    font-weight: 800;
}

.hero-subtitle {
    color: #CBD5E1;
    font-size: 17px;
}

</style>
""", unsafe_allow_html=True)


# =========================
# SIDEBAR
# =========================

with st.sidebar:

    st.title("🛡️ FraudGuard AI")
    st.caption("BEYOND THE CODE")

    page = st.radio(
        "ĐIỀU HƯỚNG",
        [
            "🏠 Tổng quan",
            "🔍 Scam Detector",
            "📊 Thông tin mô hình"
        ]
    )

    st.divider()

    st.success("● Prototype V6")

    st.caption("Hybrid Risk Engine V6")
    st.caption("Privacy Engine tích hợp")
    st.caption("AIC 2026 | Prototype")

    st.divider()

    st.caption(
        "Detect Early – Protect Smarter – Build Trust"
    )


# =========================
# TRANG TONG QUAN
# =========================

if page == "🏠 Tổng quan":

    st.markdown("""
    <div class="hero">
        <div class="hero-title">
            🛡️ FraudGuard AI
        </div>
        <div class="hero-subtitle">
            Hệ thống hỗ trợ nhận diện và cảnh báo
            tin nhắn lừa đảo tài chính bằng AI.
        </div>
        <p style="color:#00D4FF;">
            Detect Early – Protect Smarter – Build Trust
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Dữ liệu giả lập", "434")
    c2.metric("Bộ phân tích", "4")
    c3.metric("Mức cảnh báo", "4")
    c4.metric("Phiên bản", "V6")

    st.subheader("Công nghệ cốt lõi")

    c1, c2 = st.columns(2)

    with c1:

        st.info("""
        **AI Scam Detector**

        Phân tích nội dung bằng TF-IDF
        và Logistic Regression.
        """)

        st.info("""
        **Context Analyzer**

        Phân tích ngữ cảnh và dấu hiệu
        bất thường trong tin nhắn.
        """)

    with c2:

        st.info("""
        **URL Analyzer**

        Phân tích cấu trúc đường dẫn
        mà không truy cập website.
        """)

        st.info("""
        **Risk Rules**

        Đánh giá dấu hiệu rủi ro
        theo bộ quy tắc.
        """)

    st.subheader("🔐 Privacy Engine")

    st.write(
        "Che một số dạng thông tin nhạy cảm "
        "trước khi phân tích nội dung bằng AI."
    )

    st.subheader("Quy trình hoạt động")

    st.code(
        "Tin nhắn đầu vào\n"
        "       ↓\n"
        "Kiểm tra URL cục bộ\n"
        "       ↓\n"
        "Privacy Engine\n"
        "       ↓\n"
        "AI + Context + Risk Rules\n"
        "       ↓\n"
        "Hybrid Risk Engine\n"
        "       ↓\n"
        "Cảnh báo và khuyến nghị",
        language=None
    )

    st.warning(
        "Nguyên mẫu nghiên cứu trên dữ liệu giả lập. "
        "Không thay thế việc xác minh qua "
        "các kênh chính thức."
    )


# =========================
# SCAM DETECTOR
# =========================

elif page == "🔍 Scam Detector":

    st.title("🔍 Scam Detector")

    st.write(
        "Phân tích và đánh giá dấu hiệu "
        "rủi ro trong tin nhắn."
    )

    st.info(
        "Chỉ sử dụng dữ liệu giả lập. "
        "Không nhập thông tin cá nhân thật."
    )

    samples = {
        "Tự nhập nội dung": "",
        "Tin nhắn đời thường":
            "Hôm nay bạn có đi học không?",
        "Giao dịch thông thường":
            "Mình đã nhận được tiền ăn rồi.",
        "Khuyến cáo bảo mật":
            "Không chia sẻ mã OTP với người khác.",
        "Tình huống rủi ro":
            "Tình huống yêu cầu tiết lộ mã xác thực.",
        "Cảnh báo giả mạo":
            "Ngân hàng cảnh báo tin nhắn giả mạo.",
        "Kiểm tra Privacy Engine":
            "Email thử nghiệm: demo@example.com",
        "Kiểm tra URL":
            "Đường dẫn minh họa: https://example.com"
    }

    selected = st.selectbox(
        "Chọn tình huống minh họa",
        list(samples.keys())
    )

    message = st.text_area(
        "Nội dung tin nhắn",
        value=samples[selected],
        height=160,
        max_chars=3000,
        key=f"message_{selected}"
    )

    if st.button("🔍 PHÂN TÍCH RỦI RO"):

        if not message.strip():

            st.warning("Vui lòng nhập nội dung.")

        else:

            try:

                with st.spinner(
                    "FraudGuard AI đang phân tích..."
                ):

                    # Phan tich URL cuc bo
                    url_details = analyze_message_urls(
                        message
                    )

                    # Che du lieu nhay cam
                    safe_message = mask_sensitive_data(
                        message
                    )

                    # AI chi nhan noi dung da che
                    result = analyze_hybrid_risk(
                        safe_message
                    )

                if result["status"] != "success":

                    st.error(
                        "Không thể phân tích nội dung."
                    )

                else:

                    # Khoi phuc diem URL da phan tich
                    url_scores = [
                        item["risk_score"]
                        for item in url_details
                        if item["risk_score"] is not None
                    ]

                    url_score = max(
                        url_scores,
                        default=0
                    )

                    components = result[
                        "component_scores"
                    ]

                    components["url"] = url_score

                    score = round(
                        components["ml"] * 0.70
                        + components["url"] * 0.15
                        + components["context"] * 0.10
                        + components["rules"] * 0.05,
                        2
                    )

                    score = max(0, min(100, score))

                    if score >= 80:
                        level = "Rất cao"
                        color = "#EF4444"

                    elif score >= 60:
                        level = "Cao"
                        color = "#F97316"

                    elif score >= 40:
                        level = "Trung bình"
                        color = "#EAB308"

                    else:
                        level = "Thấp"
                        color = "#22C55E"

                    # PRIVACY ENGINE

                    st.divider()
                    st.subheader("🔐 Bảo vệ dữ liệu")

                    if safe_message != message.strip():

                        st.success(
                            "Nội dung đã được xử lý "
                            "bởi Privacy Engine."
                        )

                    else:

                        st.info(
                            "Không phát hiện dữ liệu "
                            "khớp các mẫu cần che."
                        )

                    with st.expander(
                        "Xem nội dung sau khi xử lý"
                    ):

                        st.text(safe_message)

                    st.caption(
                        "Che dữ liệu bằng quy tắc, "
                        "không bảo đảm ẩn danh hoàn toàn."
                    )

                    # KET QUA

                    st.subheader("Kết quả phân tích")

                    c1, c2, c3 = st.columns(3)

                    c1.metric(
                        "Điểm rủi ro",
                        f"{score:.2f}/100"
                    )

                    c2.metric(
                        "Mức cảnh báo",
                        level
                    )

                    c3.metric(
                        "Đường dẫn phát hiện",
                        len(url_details)
                    )

                    st.markdown(f"""
                    <div style="
                        background:#203247;
                        border-radius:12px;
                        height:14px;
                        overflow:hidden;
                        margin:15px 0;">
                        <div style="
                            background:{color};
                            width:{score}%;
                            height:100%;">
                        </div>
                    </div>

                    <div style="
                        border:1px solid {color};
                        border-radius:12px;
                        padding:18px;
                        color:{color};
                        font-weight:bold;
                        font-size:20px;">
                        MỨC RỦI RO: {level.upper()}
                    </div>
                    """, unsafe_allow_html=True)

                    # BIEU DO

                    st.subheader(
                        "Phân tích các thành phần"
                    )

                    chart_data = pd.DataFrame({
                        "Thành phần": [
                            "AI Model",
                            "URL Analyzer",
                            "Context Analyzer",
                            "Risk Rules"
                        ],

                        "Điểm": [
                            components["ml"],
                            components["url"],
                            components["context"],
                            components["rules"]
                        ]
                    })

                    bars = alt.Chart(
                        chart_data
                    ).mark_bar(
                        color="#00D4FF",
                        cornerRadiusEnd=5
                    ).encode(
                        x=alt.X(
                            "Điểm:Q",
                            scale=alt.Scale(
                                domain=[0, 100]
                            ),
                            title="Điểm thành phần"
                        ),

                        y=alt.Y(
                            "Thành phần:N",
                            sort=None,
                            title=None
                        ),

                        tooltip=[
                            "Thành phần",
                            "Điểm"
                        ]
                    ).properties(
                        height=240
                    )

                    st.altair_chart(
                        bars,
                        use_container_width=True
                    )

                    # GIAI THICH

                    st.subheader(
                        "Giải thích kết quả"
                    )

                    weights = {
                        "ml": 0.70,
                        "url": 0.15,
                        "context": 0.10,
                        "rules": 0.05
                    }

                    names = {
                        "ml": "AI Model",
                        "url": "URL Analyzer",
                        "context": "Context Analyzer",
                        "rules": "Risk Rules"
                    }

                    explanation = pd.DataFrame([
                        {
                            "Bộ phân tích": names[k],
                            "Điểm": components[k],
                            "Trọng số": (
                                f"{weights[k]*100:.0f}%"
                            ),
                            "Đóng góp": round(
                                components[k]
                                * weights[k], 2
                            )
                        }
                        for k in weights
                    ])

                    st.dataframe(
                        explanation,
                        hide_index=True,
                        use_container_width=True
                    )

                    st.caption(
                        "Điểm tổng hợp được tính "
                        "từ điểm thành phần và trọng số."
                    )

                    # URL DETAILS

                    if url_details:

                        st.subheader(
                            "Phân tích đường dẫn"
                        )

                        for i, item in enumerate(
                            url_details, 1
                        ):

                            with st.expander(
                                f"Đường dẫn {i}"
                            ):

                                st.write(
                                    "Điểm:",
                                    item["risk_score"]
                                )

                                st.write(
                                    "Mức đánh giá:",
                                    item["risk_level"]
                                )

                                for reason in item[
                                    "reasons"
                                ]:

                                    st.write(
                                        "•", reason
                                    )

                    # KHUYEN NGHI

                    st.subheader(
                        "Khuyến nghị an toàn"
                    )

                    if score >= 60:

                        st.error(
                            "Không vội thực hiện "
                            "yêu cầu trong tin nhắn."
                        )

                    elif score >= 40:

                        st.warning(
                            "Cần kiểm tra thêm "
                            "nguồn gốc tin nhắn."
                        )

                    else:

                        st.info(
                            "Điểm rủi ro thấp không "
                            "đồng nghĩa với an toàn."
                        )

                    st.write(
                        "• Không chia sẻ thông tin bảo mật."
                    )

                    st.write(
                        "• Xác minh qua kênh chính thức."
                    )

                    st.write(
                        "• Không truy cập liên kết "
                        "chưa được xác minh."
                    )

                    if any(
                        item["risk_score"] is None
                        for item in url_details
                    ):

                        st.warning(
                            "Có đường dẫn chưa thể "
                            "đánh giá."
                        )

                    st.caption(
                        "Điểm rủi ro là chỉ số "
                        "thử nghiệm, không phải "
                        "xác suất lừa đảo thực tế."
                    )

            except Exception as error:

                st.error(
                    "Hệ thống gặp lỗi khi phân tích."
                )

                st.caption(
                    f"Loại lỗi: {type(error).__name__}"
                )


# =========================
# THONG TIN MO HINH
# =========================

else:

    st.title("📊 Thông tin mô hình")

    st.subheader("FraudGuard AI – Model V6")

    c1, c2, c3 = st.columns(3)

    c1.metric("Tổng dữ liệu", "434")
    c2.metric("Training", "344")
    c3.metric("Validation", "90")

    st.subheader("Phân bố dữ liệu giả lập")

    distribution = pd.DataFrame({
        "Nhãn": [
            "Bình thường",
            "Rủi ro"
        ],
        "Số mẫu": [290, 144]
    })

    st.bar_chart(
        distribution.set_index("Nhãn")
    )

    st.subheader(
        "Kết quả validation giả lập"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Accuracy", "100%")
    c2.metric("Precision", "100%")
    c3.metric("Recall", "100%")
    c4.metric("F1-score", "100%")

    st.subheader(
        "So sánh kiểm tra hồi quy"
    )

    c1, c2 = st.columns(2)

    c1.metric("V4 – 7/15 mẫu", "46.67%")
    c2.metric("V6 – 14/15 mẫu", "93.33%")

    st.warning(
        "Dữ liệu giả lập có nhiều khuôn mẫu "
        "tương đồng. Kết quả chưa chứng minh "
        "độ chính xác trên tin nhắn thực tế."
    )

    st.subheader("Giới hạn hiện tại")

    st.write(
        "• Có thể cảnh báo nhầm hoặc bỏ sót rủi ro."
    )

    st.write(
        "• Chưa kiểm thử độc lập đầy đủ."
    )

    st.write(
        "• Privacy Engine chưa che được "
        "mọi dạng thông tin cá nhân."
    )

    st.write(
        "• URL Analyzer không xác minh "
        "nội dung thực tế của website."
    )


st.divider()

st.caption(
    "© 2026 FraudGuard AI | BEYOND THE CODE | "
    "AIC 2026 Research Prototype"
)
st.markdown("""
<style>

/* Chu noi dung chinh */
.stMarkdown p,
.stMarkdown li {
    color: #F8FAFC !important;
    font-size: 16px;
    line-height: 1.7;
}

/* Tieu de */
h1, h2, h3 {
    color: #00D4FF !important;
    font-weight: 750 !important;
}

/* Chu trong sidebar */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #F1F5F9 !important;
}

/* Chu phu */
[data-testid="stCaptionContainer"] p {
    color: #CBD5E1 !important;
    font-size: 14px !important;
}

/* Cac hop thong tin */
[data-testid="stAlert"] {
    background-color: #10243B !important;
    border: 1px solid #244762;
    border-radius: 12px;
}

[data-testid="stAlert"] p {
    color: #F8FAFC !important;
}

[data-testid="stAlert"] strong {
    color: #00D4FF !important;
    font-size: 18px;
}

/* Tieu de o thong ke */
[data-testid="stMetricLabel"] p {
    color: #F8FAFC !important;
    font-weight: 600;
}

/* So lieu */
[data-testid="stMetricValue"] {
    color: #00D4FF !important;
    font-weight: 700;
}

/* Nhan o nhap lieu */
[data-testid="stWidgetLabel"] p {
    color: #F8FAFC !important;
    font-weight: 600;
}

/* Noi dung o nhap */
textarea {
    color: #FFFFFF !important;
    font-size: 16px !important;
}

</style>
""", unsafe_allow_html=True)