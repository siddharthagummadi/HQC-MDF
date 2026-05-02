import subprocess
import time
import os

# Subprocess runner to handle interactive inputs reliably
def run_automated():
    proc = subprocess.Popen(
        ['python', 'runner.py'], 
        stdin=subprocess.PIPE, 
        stdout=subprocess.PIPE, 
        stderr=subprocess.PIPE,
        bufsize=0
    )

    # Send Inputs:
    # 1. Dataset Selection (Enter)
    # 2. Retraining (y)
    proc.stdin.write(b"\n")
    proc.stdin.flush()
    time.sleep(2)
    
    proc.stdin.write(b"y\n")
    proc.stdin.flush()
    
    print("Inputs sent. Waiting for execution...")
    
    # Wait and print output in real-time if possible, or just wait for completion
    stdout, stderr = proc.communicate()
    
    with open("execution_log.txt", "w") as f:
        f.write("STDOUT:\n")
        f.write(stdout.decode())
        f.write("\nSTDERR:\n")
        f.write(stderr.decode())

if __name__ == "__main__":
    run_automated()
