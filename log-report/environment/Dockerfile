FROM python:3.11-slim-bookworm@sha256:d8c581977e2316e6d19487cf86f0592965a39cbfa2f33f0ab645d9472f7a93a1

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
