# Base image with TensorFlow
FROM tensorflow/tensorflow:latest-gpu-jupyter

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git zip unzip openjdk-11-jdk python3-pip python3-setuptools \
    libncurses5 libffi-dev libssl-dev libsqlite3-dev libjpeg-dev \
    zlib1g-dev libpng-dev libgl1-mesa-dev libgles2-mesa-dev \
    libpython3-dev python3-virtualenv

# Install Python packages
RUN pip install --upgrade pip && pip install --ignore-installed \
    buildozer kivy firebase-admin flask

# Set working directory
WORKDIR /app

# Copy your code
COPY . /app