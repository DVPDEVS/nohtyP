#!/usr/bin/env bash

#? not completed.

# Python 3.10
wget https://www.python.org/ftp/python/3.10.16/Python-3.10.16.tgz
tar xzf Python-3.10.16.tgz
cd Python-3.10.16 
./configure --enable-optimizations
make altinstall

#! reminder to clean up if run inside source.
# Remove installed Python 3.10 binaries
sudo rm -f /usr/local/bin/python3.10
sudo rm -f /usr/local/bin/python3.10-config
sudo rm -f /usr/local/bin/pip3.10
sudo rm -f /usr/local/bin/pydoc3.10

# Remove Python standard library and headers
sudo rm -rf /usr/local/lib/python3.10
sudo rm -rf /usr/local/include/python3.10

# Remove downloaded source and extracted directory
cd ..
rm -rf Python-3.10.16
rm -f Python-3.10.16.tgz
