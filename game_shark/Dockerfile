FROM ubuntu:22.04

# Install all of the important things
RUN apt-get update -y && DEBIAN_FRONTEND="noninteractive" TZ="America/New_York" apt install openssh-server vim gdb gcc python3 git curl bsdmainutils nano tmux -y unzip patchelf make nano 

# Install pwndbg
RUN git clone https://github.com/pwndbg/pwndbg && cd pwndbg && ./setup.sh

RUN apt-get install python3-pip g++-multilib socat -y 

## Add source files and compile them here
RUN pip install pwntools

# Add users with specific permissions
RUN useradd -d /home/game/ -m -p game -s /bin/bash game
RUN useradd gamePriv -s /bin/bash
RUN echo "game:game" | chpasswd
RUN chown -R root:game  /home/game/

RUN cp /root/.gdbinit /home/game/.gdbinit
RUN rm /root/.gdbinit
RUN echo "set auto-load safe-path /" > /root/.gdbinit
RUN chmod 444 /home/game/.gdbinit
RUN sed -i '/PasswordAuthentication yes/c\PasswordAuthentication yes' /etc/ssh/sshd_config
WORKDIR /home/game/ 

## Add source files and compile them here
COPY start.sh /start.sh
RUN chmod +x /start.sh
COPY flags flags 
COPY game.c game.c 
COPY stats.csv stats.csv
COPY pwn_run.py pwn_run.py

RUN gcc game.c -o game -no-pie -lm -ggdb -m32
RUN sed -i 's/SC7{you_read_me_out_you_set_me_free}/TMP_FLAG/g' game.c

# Setup the permissions for the challenge
RUN chmod 775 /home/game
RUN chown root:game /home/game/game
RUN chown root:game /home/game/pwn_run.py
RUN chown root:game /home/game/stats.csv
RUN chown root:gamePriv /home/game/flags/
RUN chmod 775 /home/game

# Unlike most pwnables, we DON'T want this to be higher privileged. 
# This challenge has a testing mode locally and a remote mode for solving it
RUN chmod 555 /home/game/game
RUN chmod 440 /home/game/flags/flag1.txt
RUN chmod 440 /home/game/flags/flag2.txt
RUN chmod 440 /home/game/flags/flag3.txt
RUN chmod 444 /home/game/game.c
RUN chmod 555 /home/game/pwn_run.py
RUN chmod 444 /home/game/stats.csv

# Start up the SSH server for logging in
RUN mkdir /var/run/sshd
EXPOSE 22/tcp 
ENTRYPOINT ["/start.sh"]
