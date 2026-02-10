# Build Go binary
FROM golang:1.23.2 AS go-builder
WORKDIR /app
COPY ./go_lan/ .
RUN go build -o parser_go main.go

# Build Rust binary
FROM rust:1.85 AS rust-builder
WORKDIR /app
COPY ./rust_lan/ .
RUN cargo build --release

# Final image
FROM ubuntu:22.04
RUN apt-get update -y && apt install -y openssh-server python3 python3-pip
RUN pip install --upgrade pip
WORKDIR /app

# Copy binaries from builders
COPY --from=go-builder /app/parser_go .
COPY --from=rust-builder /app/target/release/parser_rust .
COPY ./shell_run.py .
COPY flag.txt .
COPY parser_diff.sh /usr/bin/parser_diff.sh
RUN chmod +x /usr/bin/parser_diff.sh

# Make binaries executable
RUN chmod +x parser_go parser_rust shell_run.py

RUN useradd -m -s /usr/bin/parser_diff.sh -p '' diff

RUN sed -i '/#PasswordAuthentication yes/c\PasswordAuthentication yes' /etc/ssh/sshd_config
RUN sed -i '/#PermitEmptyPasswords no/c\PermitEmptyPasswords yes' /etc/ssh/sshd_config
RUN sed -i '/UsePAM yes/c\UsePAM no' /etc/ssh/sshd_config

RUN mkdir /var/run/sshd
EXPOSE 22/tcp 
CMD [ "/usr/sbin/sshd", "-D" ]