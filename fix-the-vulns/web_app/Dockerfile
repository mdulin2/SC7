# syntax=docker/dockerfile:1
FROM python:3.10-alpine
ENV FLASK_RUN_HOST=0.0.0.0
RUN apk add --no-cache gcc musl-dev linux-headers
WORKDIR /tmp
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt
WORKDIR /app
COPY ./app .
CMD ["python3", "-m", "gunicorn", "--timeout=5", "--workers=10", "--bind=0.0.0.0:8000", "app:app"]