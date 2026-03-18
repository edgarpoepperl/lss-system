import os

print("EPOSS360 DevMemory Sync startet")

os.system("python scripts/dev_export_structure.py")
os.system("python scripts/dev_export_files.py")
os.system("python scripts/dev_export_dependencies.py")
os.system("python scripts/dev_export_git.py")

print("DevMemory vollständig aktualisiert")