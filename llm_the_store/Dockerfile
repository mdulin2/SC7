# syntax=docker/dockerfile:1
FROM python:3.14-alpine
ENV FLASK_RUN_HOST=0.0.0.0
RUN apk add --no-cache gcc musl-dev linux-headers
WORKDIR /tmp
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt
EXPOSE 1337
WORKDIR /app
COPY ./app .
CMD ["flask", "run", "--port", "8000"]
