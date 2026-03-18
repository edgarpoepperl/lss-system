import subprocess

try:

    status = subprocess.check_output(["git", "status"]).decode()

    with open("devmemory/git_status.txt", "w") as f:
        f.write(status)

    print("Git Status gespeichert")

except:
    print("Kein Git Repository gefunden")