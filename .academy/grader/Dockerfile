# Sandbox for running student scripts during grading. It has the tools the Module 1 assignments use and nothing else.
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends curl netcat-openbsd dnsutils iproute2 ca-certificates \
    && rm -rf /var/lib/apt/lists/*
RUN useradd --create-home --uid 1000 student
USER student
