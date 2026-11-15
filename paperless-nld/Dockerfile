FROM ghcr.io/paperless-ngx/paperless-ngx:3.4.2

USER root
RUN apt-get update \
 && apt-get -y --no-install-recommends install tesseract-ocr-nld \
 && rm -rf /var/lib/apt/lists/*

COPY watermark.py /usr/src/paperless/scripts/watermark.py
RUN chmod +x /usr/src/paperless/scripts/watermark.py