# ١. بەکارهێنانی وێنەی پایتۆن وەک بنچینە
FROM python:3.11-slim

# ٢. دیاریکردنی شوێنی کارکردن لەناو دۆکەردا
WORKDIR /app

# ٣. ڕێگریکردن لە دروستبوونی فایلی زیادە (.pyc)
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# ٤. دابەزاندنی پێداویستییەکانی سیستم
RUN apt-get update && apt-get install -y netcat-openbsd gcc && rm -rf /var/lib/apt/lists/*

# ٥. کۆپی کردنی فایلی requirements و دابەزاندنی کتێبخانەکان
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ٦. کۆپی کردنی هەموو کۆدەکانی پڕۆژەکە بۆ ناو دۆکەر
COPY . .

# ٧. کردنەوەی پۆرتی ٨٠٠٠ بۆ دیجانگۆ
EXPOSE 8000