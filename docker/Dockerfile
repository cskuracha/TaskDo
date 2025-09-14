# Base image with TensorFlow
FROM tensorflow/tensorflow:latest-gpu-jupyter

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git zip unzip openjdk-11-jdk python3-pip python3-setuptools \
    libncurses5 libffi-dev libssl-dev libsqlite3-dev libjpeg-dev \
    zlib1g-dev libpng-dev libgl1-mesa-dev libgles2-mesa-dev \
    libpython3-dev python3-virtualenv wget

# Install Python packages
#RUN pip install --upgrade pip && pip install --ignore-installed buildozer kivy firebase-admin flask
COPY requirements.txt /app/

RUN pip install --upgrade pip && pip install --no-cache-dir --ignore-installed -r /app/requirements.txt

# Set android environment variables
ENV ANDROID_SDK_ROOT=/opt/android-sdk
ENV ANDROID_HOME=/opt/android-sdk
ENV PATH=$ANDROID_SDK_ROOT/cmdline-tools/latest/bin:$PATH
ENV ANDROIDAPI=31
ENV ANDROIDNDK=/opt/android-ndk

# Install Android command-line tools
# Install Android SDK command-line tools
RUN mkdir -p /opt/android-sdk/cmdline-tools \
    && wget https://dl.google.com/android/repository/commandlinetools-linux-9477386_latest.zip -O /tmp/tools.zip \
    && unzip /tmp/tools.zip -d /opt/android-sdk/cmdline-tools \
    && mv /opt/android-sdk/cmdline-tools/cmdline-tools /opt/android-sdk/cmdline-tools/latest \
    && rm /tmp/tools.zip

ENV PATH="/opt/android-sdk/cmdline-tools/latest/bin:/opt/android-sdk/platform-tools:$PATH"

# Accept licenses and install components
RUN yes | sdkmanager --licenses \
    && sdkmanager "platforms;android-31" "build-tools;31.0.0" "platform-tools"



# Set working directory
WORKDIR /app

# Copy your code
COPY . /app