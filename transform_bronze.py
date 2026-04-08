import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import os

def fetch_news():
    """Hàm lấy tin tức từ RSS VNExpress chuyên mục Công nghệ."""
    url = "https://vnexpress.net/rss/so-hoa.rss"
    
    print(f"[*] Đang kết nối tới nguồn tin: {url}")
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() # Kiểm tra lỗi kết nối
        
        soup = BeautifulSoup(response.content, features="xml")
        items = soup.find_all('item')
        
        news_list = []
        for item in items:
            # Lấy thông tin cơ bản của từng bản tin
            title = item.title.text
            link = item.link.text
            pub_date = item.pubDate.text
            # Làm sạch phần mô tả (xóa bỏ thẻ HTML nếu có)
            description = BeautifulSoup(item.description.text, 'html.parser').text
            
            news_list.append({
                "title": title,
                "link": link,
                "description": description,
                "published_at": pub_date,
                "ingested_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
        
        return pd.DataFrame(news_list)
    except Exception as e:
        print(f"[!] Lỗi khi lấy tin: {e}")
        return pd.DataFrame()

def save_to_bronze(df):
    """Hàm lưu dữ liệu thô vào thư mục data/bronze."""
    # Đảm bảo thư mục tồn tại
    os.makedirs("data/bronze", exist_ok=True)
    
    # Đặt tên file theo ngày hiện tại để phân tách dữ liệu (Partitioning)
    today = datetime.now().strftime("%Y-%m-%d")
    path = f"data/bronze/news_{today}.parquet"
    
    # Lưu file định dạng Parquet (chuẩn Data Lakehouse)
    df.to_parquet(path, index=False)
    print(f"[+] Thành công: Đã lưu {len(df)} tin thô vào {path}")

if __name__ == "__main__":
    print("--- MODULE 1: DATA INGESTION ---")
    df_news = fetch_news()
    
    if not df_news.empty:
        save_to_bronze(df_news)
    else:
        print("[!] Không có dữ liệu để lưu.")