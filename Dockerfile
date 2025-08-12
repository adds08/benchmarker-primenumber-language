FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

# Install prerequisites
RUN apt-get update && apt-get install -y \
    curl wget git build-essential \
    python3 python3-pip php-cli nodejs npm golang-go unzip \
    apt-transport-https ca-certificates gnupg lsb-release software-properties-common

# Install Dart SDK
RUN wget -qO- https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add -
RUN sh -c 'wget -qO- https://storage.googleapis.com/download.dartlang.org/linux/debian/dart_stable.list > /etc/apt/sources.list.d/dart_stable.list'
RUN apt-get update && apt-get install -y dart

# Set python3 as default python
RUN update-alternatives --install /usr/bin/python python /usr/bin/python3 1

# Create working directory
WORKDIR /benchmarks

# Copy benchmark scripts and benchmark-dashboard folder into container
COPY test.py test.go test.php test.js test.dart run_benchmarks.py ./ 
COPY benchmark-dashboard ./benchmark-dashboard/

# Install node modules inside benchmark-dashboard
RUN cd benchmark-dashboard && npm install

# Expose the port your Node.js server listens on, e.g. 3000
EXPOSE 3000

# Run benchmarks, then start Node.js server
CMD bash -c "\
    python3 run_benchmarks.py && \
    echo 'Starting Node.js server...' && \
    cd benchmark-dashboard && npm start \
"
