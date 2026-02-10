FROM ubuntu:22.04 as base

# Add GDB, Python, SSH, gcc and curl
RUN apt-get update -y && DEBIAN_FRONTEND="noninteractive" TZ="America/New_York" apt install openssh-server vim python3 git curl bsdmainutils tmux tcpdump python3-pip ffmpeg -y nginx certbot python3-certbot-nginx

# include ping
RUN apt-get install iputils-ping sqlite -y

# Start script 
RUN pip install flask requests uuid PyNaCl
RUN pip install gunicorn
RUN pip3 uninstall urllib3 -y

# Code for the project
RUN mkdir /app
ADD website /app

WORKDIR /app
