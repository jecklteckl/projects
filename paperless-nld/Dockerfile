# THIS IS THE ONE
FROM ghcr.io/paperless-ngx/paperless-ngx:latest

USER root
RUN apt-get update \
 && apt-get -y install tesseract-ocr-nld \
 && rm -rf /var/lib/apt/lists/*
