# --- GIAI ĐOẠN 1: BUILDER ---
FROM python:3.10-slim AS builder

WORKDIR /app

# Cài đặt công cụ để build thư viện (nặng nhưng sẽ bị xóa ở stage sau)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
# Cài đặt thư viện vào một thư mục riêng (--user)
RUN pip install --user --no-cache-dir -r requirements.txt

# --- GIAI ĐOẠN 2: RUNNER (THỰC THI) ---
FROM python:3.10-slim

WORKDIR /app

# Chỉ copy những thư viện đã cài xong từ stage builder sang
COPY --from=builder /root/.local /root/.local
COPY . .

RUN find /root/.local -name "*.pyc" -delete && \
    find /root/.local -name "__pycache__" -delete && \
    rm -rf /root/.local/share/doc/*
    
# Cập nhật PATH để Python nhận diện được thư viện trong .local
ENV PATH=/root/.local/bin:$PATH

# Lệnh chạy chuỗi pipeline
CMD ["sh", "-c", "python transform_bronze.py && python transform_silver.py && python transform_gold.py"]