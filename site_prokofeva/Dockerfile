FROM python:3.11
WORKDIR /app
# Установка системных зависимостей для Pillow
RUN apt-get update && apt-get install -y libjpeg-dev zlib1g-dev
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]