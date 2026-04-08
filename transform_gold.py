import os
import duckdb
from groq import Groq
from dotenv import load_dotenv

def run_gold_pipeline():
    # 1. Cấu hình nạp API Key
    env_file = "groq_api_key.env"
    load_dotenv(dotenv_path=env_file)
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("[!] LỖI: Không tìm thấy GROQ_API_KEY!")
        return

    client = Groq(api_key=api_key)
    con = duckdb.connect()
    
    print("--- MODULE 3: GENERATING GOLD REPORT ---")
    print("[*] Đang trích xuất dữ liệu từ Silver Layer...")

    try:
        parquet_path = 'data/silver/cleaned_news.parquet'
        if not os.path.exists(parquet_path):
            print(f"[!] Lỗi: Không tìm thấy file dữ liệu tại {parquet_path}")
            return

        # QUAN TRỌNG: Kiểm tra xem file Silver của bạn có cột 'description' không?
        # Nếu ở Module Silver bạn không lưu description, hãy bỏ nó ra khỏi câu SELECT này.
        df = con.execute(f"SELECT title FROM read_parquet('{parquet_path}') LIMIT 20").df()
        
        if df.empty:
            print("[!] Cảnh báo: Dữ liệu Silver trống!")
            return

        # Tạo context chỉ với Title (vì Silver của bạn đang chỉ có Title)
        context_text = "\n".join([f"- {row['title']}" for _, row in df.iterrows()])

        print("[*] Đang gửi dữ liệu tới Groq (Llama 3) phân tích...")

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system", 
                    "content": "Bạn là chuyên gia phân tích tin tức công nghệ. Hãy tóm tắt danh sách tiêu đề tin sau thành một bản tin tổng hợp chuyên nghiệp bằng Tiếng Việt."
                },
                {"role": "user", "content": context_text}
            ],
            temperature=0.5
        )

        gold_text = completion.choices[0].message.content

        # 4. Lưu vào Gold Layer
        os.makedirs("data/gold", exist_ok=True)
        report_file = "data/gold/daily_report.txt"
        with open(report_file, "w", encoding="utf-8") as f:
            f.write(gold_text)

        print(f"[+] THÀNH CÔNG! Bản tin đã sẵn sàng tại: {report_file}")

    except Exception as e:
        print(f"[!] Lỗi phát sinh tại Gold Layer: {e}")

# Gọi hàm thực thi
if __name__ == "__main__":
    run_gold_pipeline()