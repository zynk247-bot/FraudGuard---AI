# 🛡️ FraudGuard AI V6

> Detect Early – Protect Smarter – Build Trust

## 1. Thông tin dự án

- Đội thi: BEYOND THE CODE
- Cuộc thi: AI Automation Innovation Challenge 2026
- Vòng thi: Breakthrough Round
- Nhóm chủ đề: 3
- Phiên bản: V6
- Trường Đại học Ngân hàng TP. Hồ Chí Minh (HUB)

## 2. Giới thiệu

FraudGuard AI là giải pháp ứng dụng trí tuệ nhân tạo
nhằm nhận diện và cảnh báo nguy cơ lừa đảo tài chính
thông qua phân tích nội dung tin nhắn và đường dẫn.

Sản phẩm hỗ trợ người dùng nhận biết các dấu hiệu
rủi ro trước khi đưa ra quyết định.

## 3. Tính năng hiện tại

- Scam Detector: Phân tích nội dung tin nhắn.
- AI Model: Phân loại tin nhắn bằng Machine Learning.
- URL Analyzer: Phân tích đặc điểm của đường dẫn.
- Context Analyzer: Phân tích ngữ cảnh.
- Risk Rules: Nhận diện dấu hiệu rủi ro theo quy tắc.
- Privacy Engine: Che một số thông tin nhạy cảm.
- Hybrid Risk Engine: Tổng hợp điểm rủi ro.
- Risk Visualization: Trực quan hóa kết quả.
- Safety Recommendations: Đề xuất biện pháp an toàn.

## 4. Công nghệ sử dụng

- Python 3.15
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Altair
- Regular Expressions (Regex)
- Natural Language Processing (NLP)
- TF-IDF
- Logistic Regression

## 5. Kiến trúc hệ thống

```mermaid
flowchart TD
    A[User Input] --> B[Privacy Engine]
    A --> D[URL Analyzer]
    B --> C[AI Model]
    B --> E[Context Analyzer]
    B --> F[Risk Rules]
    C --> G[Hybrid Risk Engine]
    D --> G
    E --> G
    F --> G
    G --> H[Risk Classification]
    H --> I[Safety Recommendations]
    H --> J[Result Dashboard]
```

## 6. Hybrid Risk Engine

Điểm rủi ro được tổng hợp từ bốn thành phần:

| Thành phần | Trọng số |
|---|---:|
| AI Model | 70% |
| URL Analyzer | 15% |
| Context Analyzer | 10% |
| Risk Rules | 5% |

Công thức:

Risk Score = 0.70 × AI Score
           + 0.15 × URL Score
           + 0.10 × Context Score
           + 0.05 × Rule Score

Các trọng số hiện tại mang tính thử nghiệm,
chưa được tối ưu bằng kiểm thử độc lập.

## 7. Phân loại mức độ rủi ro

| Điểm rủi ro | Mức độ |
|---|---|
| 0 đến dưới 40 | Thấp |
| 40 đến dưới 60 | Trung bình |
| 60 đến dưới 80 | Cao |
| 80 đến 100 | Rất cao |

Điểm rủi ro không phải xác suất lừa đảo đã hiệu chuẩn.

## 8. Dữ liệu và mô hình AI

Mô hình V6 được huấn luyện trên dữ liệu giả lập.

- Tổng số mẫu: 434
- Tin nhắn thông thường: 290
- Mẫu có dấu hiệu rủi ro: 144
- Tập huấn luyện: 344 mẫu
- Tập validation: 90 mẫu
- Số nhóm dữ liệu: 40
- Thuật toán: Logistic Regression
- Trích xuất đặc trưng: Word và Character TF-IDF
- Phương pháp chia dữ liệu: StratifiedGroupKFold

## 9. Kết quả đánh giá ban đầu

| Chỉ số validation | Kết quả |
|---|---:|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1-score | 100% |

Các kết quả trên chỉ phản ánh tập validation
giả lập của V6, không đại diện cho hiệu quả
trên dữ liệu thực tế.

Dữ liệu có thể chứa các mẫu diễn đạt tương đồng,
dẫn đến kết quả đánh giá cao hơn khả năng tổng quát
hóa thực tế của mô hình.

Kết quả kiểm thử độc lập: Đang cập nhật.

## 10. Cấu trúc gói sản phẩm demo

```text
FraudGuard_AI/
├── .streamlit/
│   └── config.toml
├── core/
│   ├── hybrid_risk_engine.py
│   ├── context_analyzer.py
│   ├── url_analyzer.py
│   ├── risk_rules.py
│   ├── privacy.py
│   ├── scam_model_v6.pkl
│   └── scam_config_v6.json
├── app.py
├── requirements_demo.txt
├── START_FRAUDGUARD.bat
└── README.md
```

## 11. Hướng dẫn cài đặt

Yêu cầu:

- Windows
- Python 3.15
- Kết nối Internet khi cài đặt thư viện

Mở CMD tại thư mục dự án.

Tạo môi trường Python:

```bash
py -3.15 -m venv .venv
```

Cài đặt thư viện:

```bash
.venv\Scripts\python.exe -m pip install -r requirements_demo.txt
```

## 12. Khởi chạy sản phẩm

Chạy file:

```text
START_FRAUDGUARD.bat
```

Hoặc sử dụng lệnh:

```bash
.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
```

Truy cập trình duyệt:

http://127.0.0.1:8502

## 13. Hướng dẫn sử dụng

1. Mở FraudGuard AI.
2. Chọn Scam Detector.
3. Nhập nội dung tin nhắn giả lập.
4. Nhấn nút phân tích.
5. Xem điểm và mức độ rủi ro.
6. Xem giải thích của từng thành phần.
7. Tham khảo khuyến nghị an toàn.

## 14. Bảo mật và quyền riêng tư

- Xử lý dữ liệu tại môi trường chạy cục bộ.
- Che một số thông tin nhạy cảm bằng Regex.
- Không chủ động truy cập các URL được phân tích.
- Không sử dụng dữ liệu thật của khách hàng trong demo.
- Không nhập thông tin cá nhân hoặc thông tin
  tài chính thực tế vào sản phẩm thử nghiệm.

Privacy Engine không bảo đảm ẩn danh hoàn toàn.

## 15. Giới hạn hiện tại

- Dữ liệu huấn luyện còn hạn chế.
- Dữ liệu chủ yếu được tạo theo mẫu giả lập.
- Mô hình chưa được xác thực trên dữ liệu thực tế.
- Có khả năng cảnh báo nhầm hoặc bỏ sót rủi ro.
- URL Analyzer chưa kiểm tra uy tín tên miền
  hoặc nội dung website theo thời gian thực.
- Trọng số Hybrid Risk Engine chưa được tối ưu.
- Privacy Engine chưa nhận diện mọi loại dữ liệu cá nhân.
- Sản phẩm chưa tích hợp với hệ thống ngân hàng.

## 16. Định hướng phát triển

Giai đoạn 1:
- Hoàn thiện Scam Detector.
- Mở rộng dữ liệu hợp lệ.
- Kiểm thử độc lập và cải thiện mô hình.

Giai đoạn 2:
- Nghiên cứu tích hợp nguồn đánh giá uy tín URL.
- Nâng cao khả năng bảo vệ dữ liệu.
- Thử nghiệm trong môi trường kiểm soát.

Giai đoạn 3:
- Nghiên cứu Transaction Monitor.
- Nghiên cứu Identity Shield.
- Đánh giá khả năng tích hợp hệ thống ngân hàng.

Transaction Monitor và Identity Shield hiện chỉ
là định hướng phát triển, chưa được triển khai.

## 17. Khai báo sử dụng AI

Nhóm sử dụng công cụ AI tạo sinh để hỗ trợ
nghiên cứu, xây dựng mã nguồn, xử lý lỗi,
soạn tài liệu và phát triển sản phẩm.

Việc sử dụng AI được khai báo trong phụ lục
của đề án theo thể lệ AIC 2026.

## 18. Tuyên bố miễn trừ

FraudGuard AI V6 là sản phẩm mẫu phục vụ
nghiên cứu, học tập và cuộc thi AIC 2026.

Kết quả phân tích chỉ mang tính tham khảo,
không thay thế kết luận của ngân hàng hoặc
cơ quan có thẩm quyền.

## 19. Đội ngũ phát triển

BEYOND THE CODE

AI Automation Innovation Challenge 2026

Banking University of Ho Chi Minh City

**Detect Early – Protect Smarter – Build Trust**

## Cập nhật ngày 14/12/2026

### Hệ thống mẫu minh họa mở rộng

FraudGuard AI V6 bổ sung 70 mẫu minh họa,
được chia thành 7 danh mục:

- Tin nhắn đời thường: 10 mẫu.
- Giao dịch thông thường: 10 mẫu.
- Khuyến cáo bảo mật: 10 mẫu.
- Tình huống rủi ro: 10 mẫu.
- Cảnh báo giả mạo: 10 mẫu.
- Privacy Engine: 10 mẫu.
- Kiểm tra URL: 10 mẫu.

### Chức năng mới

- Đổi mẫu ngẫu nhiên trong từng danh mục.
- Không lặp lại ngay mẫu đang hiển thị.
- Hỗ trợ nhập nội dung thủ công.
- Phân tích và giải thích điểm rủi ro.

### Phạm vi cập nhật

- Giữ nguyên mô hình Machine Learning V6.
- Giữ nguyên Hybrid Risk Engine.
- Không thay đổi dữ liệu huấn luyện.
- Đã kiểm thử chức năng trên 7 danh mục.

70 mẫu trên chỉ phục vụ minh họa sản phẩm,
không phải bộ dữ liệu kiểm thử độc lập.
Kết quả kiểm thử chức năng không đồng nghĩa
với độ chính xác phân loại 100%.
