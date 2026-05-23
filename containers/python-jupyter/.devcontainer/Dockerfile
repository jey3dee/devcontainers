FROM python:3.12-slim-bookworm

ENV DEBIAN_FRONTEND="noninteractive"

# Install core CLI development tools strictly as root.
RUN apt-get update && apt-get install -y --no-install-recommends \
    sudo \
    git \
    nano \
    tmux \
    && rm -rf /var/lib/apt/lists/*

# Upgrade python tools system-wide.
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir pip-tools pre-commit ipykernel

