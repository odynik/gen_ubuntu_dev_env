FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
ENV SPARK_VERSION=3.5.0
ENV HADOOP_VERSION=3

# Base tools
RUN apt-get update && apt-get install -y \
    openjdk-17-jdk \
    python3 \
    python3-pip \
    curl \
    wget \
    ssh \
    sudo \
    nano \
    net-tools \
    iputils-ping

# Install Python packages
RUN pip install pyspark 

# Create a workspace directory for development
RUN mkdir -p /workspace
WORKDIR /workspace

# SSH setup (optional, for remote connection via SSH)
RUN mkdir /var/run/sshd
RUN echo 'root:root' | chpasswd
RUN sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin yes/' /etc/ssh/sshd_config

EXPOSE 22 4040 8080

# Default to bash (enables interactive shell)
CMD ["/bin/bash"]
