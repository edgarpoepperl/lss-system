import subprocess

output = subprocess.check_output(["pip", "freeze"]).decode()

with open("devmemory/dependencies.txt", "w") as f:
    f.write(output)

print("Dependencies gespeichert")