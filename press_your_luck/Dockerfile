FROM ubuntu:22.04 as base

# Add GDB, Python, SSH, gcc and curl
RUN apt-get update -y 
RUN DEBIAN_FRONTEND="noninteractive" TZ="America/New_York" apt install openssh-server vim gdb gcc python3 git curl bsdmainutils tmux tcpdump sqlite3 python3-pip ffmpeg nginx -y 

# Start script 
COPY start.sh start.sh 
RUN chmod +x start.sh
RUN pip install flask scipy websockets==13.0 gunicorn

# Frontend code
RUN mkdir /frontend
ADD frontend /frontend

# Backend code
RUN mkdir /backend
ADD backend /backend

# Generate an SSL cert
#COPY nginx.conf /etc/nginx/sites-enabled/default
