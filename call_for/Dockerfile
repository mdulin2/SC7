# The actual runtime of this challenge
FROM ubuntu:22.04

RUN apt-get update -y && \
    DEBIAN_FRONTEND="noninteractive" TZ="America/New_York" apt-get install -y python3 socat && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY chall.py ./chall.py
RUN chmod +x ./chall.py

ENV FLAG="SC6{W0@h_y0u_br0k3_0ut!}"

EXPOSE 11111/tcp
CMD ["socat", "TCP-LISTEN:11111,fork", "EXEC:'python3 -i ./chall.py',pty,setsid,ctty,stderr"]