FROM ubuntu:24.04

# Add GDB, Python, SSH, gcc and curl
RUN apt-get update -y && DEBIAN_FRONTEND="noninteractive" TZ="America/New_York" apt install openssh-server vim gcc python3 git curl bsdmainutils nano tmux -y python3-pip strace file

# Install 'gef' debugger
RUN apt-get install gdb -y
RUN export LC_CTYPE=C.UTF-8
ENV LC_CTYPE "C.UTF-8" 
RUN bash -c "$(curl -fsSL https://gef.blah.cat/sh)"

## Setup the 'dead' user 
RUN useradd -d /home/dead/ -m -p dead -s /bin/bash dead
RUN echo "dead:dead" | chpasswd
RUN useradd deadPriv -s /bin/sh
RUN chown -R root:dead  /home/dead

## Setup the 'ret2win' user 
RUN useradd -d /home/ret2win/ -m -p ret2win -s /bin/bash ret2win
RUN echo "ret2win:ret2win" | chpasswd
RUN useradd ret2winPriv -s /bin/sh
RUN chown -R root:ret2win  /home/ret2win

# Flag files
ADD ./flag1.txt /home/ret2win/flag.txt
ADD ./flag2.txt /home/dead/flag.txt

ADD ./start.sh /start.sh
RUN chmod +x /start.sh

# Copy in the files
ADD dead.c /home/dead/dead.c
ADD ret2win.c /home/ret2win/ret2win.c

# Compile the code for these challenges
RUN gcc /home/dead/dead.c -o /home/dead/dead -z execstack -O0 -ggdb -fno-stack-protector -no-pie
RUN gcc /home/ret2win/ret2win.c -o /home/ret2win/ret2win -z execstack -O0 -ggdb -fno-stack-protector -no-pie

RUN chown root:dead /home/dead/dead
RUN chown root:deadPriv /home/dead/flag.txt
RUN chmod 6755 /home/dead/dead
RUN chmod 440 /home/dead/flag.txt
RUN chmod 744 /home/dead/dead.c


RUN chown root:ret2win /home/ret2win/ret2win
RUN chown root:ret2winPriv /home/ret2win/flag.txt
RUN chmod 6755 /home/ret2win/ret2win
RUN chmod 440 /home/ret2win/flag.txt
RUN chmod 744 /home/ret2win/ret2win.c

# Setup GDB properly for all of the other users
RUN chmod 755 /root/.gef-*
RUN cp /root/.gef-* /home/dead/
RUN cp /root/.gef-* /home/ret2win/

RUN cp /root/.gdbinit /home/dead/.gdbinit
RUN cp /root/.gdbinit /home/ret2win/.gdbinit

# SSH server startup. When launching this, specify which port that the SSH (locally port 22) will be bounded to
RUN mkdir /var/run/sshd
EXPOSE 22/tcp 
ENTRYPOINT /start.sh

