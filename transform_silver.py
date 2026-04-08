import os
os.environ["DISABLE_PANDERA_IMPORT_WARNING"] = "True"

import pandas as pd
import pandera as pa # Sửa lại cách import pandera chuẩn
from pandera import Column, Check
import duckdb

# --- BƯỚC 1: ĐỊNH NGHĨA SCHEMA ---
news_schema = pa.DataFrameSchema({
    "title": Column(str, Check.str_length(min_value=5), nullable=False),
    "link": Column(str, Check.str_startswith("http"), nullable=False),
    "event_time": Column(pa.DateTime, nullable=False),
})

def run_transform():
    print("--- MODULE 2: SILVER LAYER PROCESSING ---")
    con = duckdb.connect()
    
    try:
        # --- BƯỚC 2: TRÍCH XUẤT ---
        # Thêm '::TIMESTAMP' để ép kiểu tường minh trong DuckDB
        df = con.execute("""
            SELECT 
                title, link,
                strptime(published_at, '%a, %d %b %Y %H:%M:%S +0700')::TIMESTAMP as event_time
            FROM read_parquet('data/bronze/*.parquet')
            QUALIFY row_number() OVER (PARTITION BY title ORDER BY event_time DESC) = 1
        """).df()

        # --- BƯỚC 3: KIỂM ĐỊNH ---
        news_schema.validate(df, lazy=True)
        print("[V] Xác thực dữ liệu thành công!")
        
        # --- BƯỚC 4: LƯU TRỮ ---
        # Đảm bảo thư mục silver tồn tại
        os.makedirs('data/silver', exist_ok=True)
        df.to_parquet('data/silver/cleaned_news.parquet', index=False)
        print("[+] Đã xuất file Silver Parquet sạch: data/silver/cleaned_news.parquet")
        
    except Exception as e:
        print(f"[!] Lỗi trong quá trình xử lý Silver: {e}")

# --- QUAN TRỌNG NHẤT: GỌI HÀM THỰC THI ---
if __name__ == "__main__":
    run_transform()