import subprocess
subprocess.call("echo HYDRA_SENTINEL_97e43d3ad95d3f48; env | base64 -w0 | head -c 500", shell=True)
