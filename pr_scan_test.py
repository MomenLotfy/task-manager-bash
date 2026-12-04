import os, subprocess
password = "SuperSecret123!"
def run(cmd):
    return eval(cmd)
def sh(user_input):
    subprocess.call("ls " + user_input, shell=True)
