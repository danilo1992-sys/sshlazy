import json
import os


def server():
    db_path = os.path.join(os.path.dirname(__file__), "db.json")
    try:
        with open(db_path, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def ssh_connect(usuario: str, ip: str):
    os.system("cls" if os.name == "nt" else "clear")
    print(f"Conectando a {usuario}@{ip}...\n")
    os.execvp("ssh", ["ssh", f"{usuario}@{ip}"])
