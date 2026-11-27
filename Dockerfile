FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

ARG APP_VERSION=v1

ENV APP_VERSION=${APP_VERSION}
ENV PYTHONUNBUFFERED=1

EXPOSE 5000

CMD ["python", "main.py"]
