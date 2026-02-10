FROM ubuntu:24.04

# Add GDB, Python, SSH, gcc and curl
RUN apt-get update -y && apt install -y openssh-server python3 python3-pip gcc
#RUN pip install --upgrade pip

WORKDIR /home/cat

# Create the challenge files for challenge 1
COPY flags/flag1.txt flag.txt
RUN chmod 444 flag.txt

RUN useradd -d /home/cat -p cat -m -s /bin/bash cat && \
    chown root:root flag.txt
RUN echo "cat:cat" | chpasswd

# RUN sed -i '/#PasswordAuthentication yes/c\PasswordAuthentication yes' /etc/ssh/sshd_config
#RUN sed -i '/#PermitEmptyPasswords no/c\PermitEmptyPasswords yes' /etc/ssh/sshd_config
#RUN sed -i '/UsePAM yes/c\UsePAM no' /etc/ssh/sshd_config

# what type of file is this? 
# strings 
WORKDIR /home/bs

# Create the challenge files for challenge 1
COPY binary.c .

RUN useradd -d /home/bs -p bs -m -s /bin/bash bs && \
    chown root:root binary.c
RUN echo "bs:bs" | chpasswd

# Replace <FLAG> in binary.c with the contents of flag2.txt
COPY flags/flag2.txt flag.txt
RUN awk -v r="$(cat flag.txt)" '{gsub(/<FLAG>/, r)}1' binary.c > binary_patched.c
RUN gcc -o binary binary_patched.c -O0
RUN rm binary_patched.c binary.c flag.txt
RUN chmod 555 binary && chown root:root binary


WORKDIR /home/uniq

# Create the challenge files for challenge 1
COPY create.py .
COPY flags/flag3.txt flag3.txt

RUN useradd -d /home/uniq -p uniq -m -s /bin/bash uniq && \
chown root:root create.py
RUN echo "uniq:uniq" | chpasswd

# Creates the 'flags.txt' file for the challenge
RUN python3 create.py 
RUN chmod 555 flags.txt && chown root:root flags.txt
RUN rm create.py flag3.txt

RUN mkdir /var/run/sshd
EXPOSE 22/tcp 
ENTRYPOINT service ssh restart && sleep 5d

