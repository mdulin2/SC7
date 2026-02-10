
# The actual runtime of this challenge
FROM ubuntu:24.04

# # Add GDB, Python, SSH, gcc and curl
RUN apt-get update -y && DEBIAN_FRONTEND="noninteractive" TZ="America/New_York" apt install openssh-server vim python3 git curl bsdmainutils nano tmux file build-essential -y

WORKDIR /shamir_secrets
COPY src /shamir_secrets/
RUN chmod -R 777 /shamir_secrets/
COPY flags /flags
RUN chmod -R 777 /flags/

RUN useradd -m -s /usr/bin/shamir1.sh -p '' shamir1
RUN useradd -m -s /usr/bin/shamir2.sh -p '' shamir2
RUN useradd -m -s /usr/bin/shamir3.sh -p '' shamir3
RUN useradd -m -s /usr/bin/shamir4.sh -p '' shamir4

RUN echo "#!/bin/bash\npython3 /shamir_secrets/build_points.py" > /usr/bin/shamir1.sh
RUN echo "#!/bin/bash\npython3 /shamir_secrets/reconstruct_secret.py" > /usr/bin/shamir2.sh
RUN echo "#!/bin/bash\npython3 /shamir_secrets/interactive_keygen.py" > /usr/bin/shamir3.sh
RUN echo "#!/bin/bash\npython3 /shamir_secrets/interactive_keygen_mod.py" > /usr/bin/shamir4.sh

RUN chmod +x /usr/bin/shamir1.sh
RUN chmod +x /usr/bin/shamir2.sh
RUN chmod +x /usr/bin/shamir3.sh
RUN chmod +x /usr/bin/shamir4.sh

RUN sed -i 's/#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config && \
    sed -i 's/#\?PermitEmptyPasswords.*/PermitEmptyPasswords yes/' /etc/ssh/sshd_config

# Use pam_permit.so to auto-accept logins
RUN cp /etc/pam.d/sshd /etc/pam.d/sshd.bak && \
    echo 'auth sufficient pam_permit.so' > /etc/pam.d/sshd && \
    echo 'account required pam_permit.so' >> /etc/pam.d/sshd

RUN mkdir /var/run/sshd
EXPOSE 22/tcp 
CMD [ "/usr/sbin/sshd", "-D" ]
