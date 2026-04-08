# AI Market Intelligence Pipeline

[![Python](https://img.shields.io/badge/Python-3.10-blue.svg)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Optimized-blue.svg)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Hệ thống thu thập và phân tích tin tức thị trường tự động sử dụng kiến trúc dữ liệu hiện đại (**Medallion Architecture**). Dự án kết hợp sức mạnh của **Llama 3 (via Groq)** để tóm tắt thông tin và **DuckDB** để xử lý dữ liệu hiệu năng cao.

---

## Tính năng nổi bật

* **ETL Pipeline tự động:** Quy trình xử lý dữ liệu 3 lớp (Bronze -> Silver -> Gold) chuẩn chuyên nghiệp.
* **AI Insight:** Tự động tóm tắt hàng chục bản tin công nghệ thành một báo cáo súc tích bằng Tiếng Việt.
* **Tối ưu hóa Docker:** Sử dụng Multi-stage build để giảm dung lượng Image từ **2.34GB xuống còn 1.02GB**.
* **Kiểm định dữ liệu:** Tích hợp **Pandera** để đảm bảo chất lượng dữ liệu (Data Quality) trước khi phân tích.
* **Dashboard trực quan:** Hiển thị dữ liệu thời gian thực và báo cáo AI thông qua Streamlit.

---

## Kiến trúc hệ thống (Medallion Architecture)

Dữ liệu di chuyển qua các giai đoạn:
1.  **Bronze (Raw):** Thu thập tin tức từ các nguồn RSS (VnExpress SoHoa...) và lưu dưới dạng Parquet.
2.  **Silver (Cleaned):** Làm sạch dữ liệu, xử lý định dạng thời gian và xác thực schema bằng Pandera.
3.  **Gold (Analytics):** Sử dụng LLM (Llama 3.3 70B) để trích xuất thông tin quan trọng và tạo báo cáo.



---

## Tech Stack

| Thành phần | Công nghệ sử dụng |
| :--- | :--- |
| **Ngôn ngữ** | Python 3.10 |
| **Xử lý dữ liệu** | Pandas, DuckDB |
| **Xác thực dữ liệu** | Pandera |
| **Mô hình AI** | Llama 3.3 (Groq API) |
| **Giao diện** | Streamlit |
| **Đóng gói** | Docker (Multi-stage build) |

---

## Hướng dẫn cài đặt & Chạy dự án

### 1. Chuẩn bị
* Đã cài đặt Docker & Git.
* Có API Key từ [Groq Cloud](https://console.groq.com/).

### 2. Cài đặt
```bash
# Clone dự án
git clone [https://github.com/your_username/AI-Market-Intelligence-Pipeline.git](https://github.com/your_username/AI-Market-Intelligence-Pipeline.git)
cd AI-Market-Intelligence-Pipeline

# Tạo file cấu hình API Key
echo "GROQ_API_KEY=gsk_your_key_here" > groq_api_key.env