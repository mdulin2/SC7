#!/bin/bash 

# Disable ASLR
echo 0 | tee /proc/sys/kernel/randomize_va_space

echo 0 | tee /proc/sys/kernel/yama/ptrace_scope

# Turn on SSH 
service ssh restart

# Make it impossible to modify the game files as the 'game' user but able to add files in the directory still
chattr +i /home/game/game
chattr +i /home/game/pwn_run.py
chattr +i /home/game/stats.csv
chattr +i /home/game/game.c
chattr +i /home/game/.gdbinit

su gamePriv 
echo $whoami
# Start challenge listener as root
socat TCP-LISTEN:10000,reuseaddr,fork EXEC:"python3 pwn_run.py",pty,stderr
