FROM ubuntu:22.04

# Add GDB, Python, SSH, gcc and curl
RUN apt-get update -y && apt install -y openssh-server python3 python3-pip gcc 
RUN pip install --upgrade pip

WORKDIR /usr/bin

COPY flag.txt .
COPY int_to_float.cpp .
RUN g++ int_to_float.cpp -o int_to_float

WORKDIR /usr/share/
COPY flag.txt .

RUN useradd -m -s /usr/bin/int_to_float -p '' float

RUN sed -i '/#PasswordAuthentication yes/c\PasswordAuthentication yes' /etc/ssh/sshd_config
RUN sed -i '/#PermitEmptyPasswords no/c\PermitEmptyPasswords yes' /etc/ssh/sshd_config
RUN sed -i '/UsePAM yes/c\UsePAM no' /etc/ssh/sshd_config

RUN mkdir /var/run/sshd
EXPOSE 22/tcp 
CMD [ "/usr/sbin/sshd", "-D" ]
