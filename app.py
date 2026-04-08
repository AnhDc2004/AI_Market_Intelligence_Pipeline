import streamlit as st
import duckdb
import pandas as pd
import os

# 1. Cấu hình trang
st.set_page_config(
    page_title="AI Market Intelligence", 
    page_icon="🚀", 
    layout="wide"
)

# Thêm CSS tùy chỉnh để làm bảng đẹp hơn
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    stMetric {
        background-color: #161b22;
        padding: 15px;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🚀 AI Market Intelligence Dashboard")
st.sidebar.header("⚙️ Cấu hình")
st.sidebar.info("Hệ thống tự động cập nhật dữ liệu từ VNExpress & phân tích bởi Llama 3 (Groq).")

# 2. Đọc dữ liệu từ Silver Layer (Sử dụng DuckDB để tối ưu tốc độ)
@st.cache_data # Cache dữ liệu để tránh đọc file liên tục mỗi khi F5
def load_data():
    if not os.path.exists('data/silver/'):
        return pd.DataFrame()
    con = duckdb.connect()
    # Lấy các cột cần thiết và sắp xếp tin mới nhất lên đầu
    query = "SELECT event_time, title, link FROM read_parquet('data/silver/*.parquet') ORDER BY event_time DESC"
    return con.execute(query).df()

df = load_data()

# 3. Hiển thị thống kê nhanh
col1, col2 = st.columns(2)
with col1:
    st.metric("📊 Tổng số bản tin hôm nay", len(df), delta=f"{len(df)} tin mới")
with col2:
    st.metric("🤖 Trí tuệ nhân tạo", "Llama 3 (8B)", delta="Online")

# 4. Hiển thị nội dung bản tin Gold (Report từ Groq)
st.subheader("📝 Báo cáo tóm tắt thông minh")
if st.checkbox("Kích hoạt trợ lý AI (Grok Summary)", value=True):
    report_path = "data/gold/daily_report.txt"
    if os.path.exists(report_path):
        with open(report_path, "r", encoding="utf-8") as f:
            st.info(f.read())
    else:
        st.warning("⚠️ Chưa có bản tin Gold. Vui lòng chạy Module Gold trước.")

st.divider()

# 5. Hiển thị bảng dữ liệu chi tiết với Column Config
st.subheader("🔍 Dữ liệu chi tiết")

if not df.empty:
    st.dataframe(
        df,
        column_config={
            "event_time": st.column_config.DatetimeColumn(
                "⏰ Thời gian",
                format="D MMM YYYY, HH:mm",
                width="medium",
            ),
            "title": st.column_config.TextColumn(
                "📰 Tiêu đề bản tin",
                width="large",
                help="Tiêu đề bài viết đã qua xác thực bởi Pandera"
            ),
            "link": st.column_config.LinkColumn(
                "🔗 Nguồn tin",
                display_text="Xem bài gốc", # Biến link dài thành chữ "Xem bài gốc"
                width="small",
            ),
        },
        hide_index=True,
        use_container_width=True
    )
else:
    st.error("❌ Không tìm thấy dữ liệu trong lớp Silver.")

# 6. Chân trang
st.sidebar.markdown("---")
st.sidebar.caption("© 2026 AI Market Intelligence Pipeline")