FROM ubuntu:22.04

# Add GDB, Python, SSH, gcc and curl
RUN apt-get update -y && apt install -y openssh-server python3 python3-pip
RUN pip install --upgrade pip 

WORKDIR /usr/bin

COPY src/run_babymatrix.sh .
RUN chmod +x run_babymatrix.sh
COPY src/run_easylattice.sh .
RUN chmod +x run_easylattice.sh
COPY src/run_hardlattice.sh .
RUN chmod +x run_hardlattice.sh

WORKDIR /usr/share/lattice

COPY src/requirements.txt .
COPY src/babymatrix.py .
COPY src/easylattice.py .
COPY src/hardlattice.py .

RUN pip install --no-cache-dir -r requirements.txt 

RUN useradd -m -s /usr/bin/run_babymatrix.sh -p '' pointing1
RUN useradd -m -s /usr/bin/run_easylattice.sh -p '' pointing2
RUN useradd -m -s /usr/bin/run_hardlattice.sh -p '' pointing3

RUN sed -i '/#PasswordAuthentication yes/c\PasswordAuthentication yes' /etc/ssh/sshd_config
RUN sed -i '/#PermitEmptyPasswords no/c\PermitEmptyPasswords yes' /etc/ssh/sshd_config
RUN sed -i '/UsePAM yes/c\UsePAM no' /etc/ssh/sshd_config

RUN mkdir /var/run/sshd
EXPOSE 22/tcp 
CMD [ "/usr/sbin/sshd", "-D" ]
