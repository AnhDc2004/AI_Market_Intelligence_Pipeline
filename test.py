import os

report_path = "data/gold/daily_report.txt"

if os.path.exists(report_path):
    with open(report_path, "r", encoding="utf-8") as f:
        content = f.read()
        word_count = len(content.split())
        
        print(f"--- BÁO CÁO CHẤT LƯỢNG GOLD LAYER ---")
        print(f"[*] Trạng thái: Đã tìm thấy file.")
        print(f"[*] Độ dài: {word_count} từ.")
        print(f"[*] 100 ký tự đầu tiên: \n{content[:100]}...")
        
        if word_count < 50:
            print("[!] Cảnh báo: Nội dung quá ngắn, AI có thể đã gặp lỗi tóm tắt.")
else:
    print("[!] Lỗi: File Gold chưa được tạo!")