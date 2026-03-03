import json
from pathlib import Path
import argparse

DATA_FILE = Path("data.json")

def load() -> list:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text())

def save(tasks: list):
    DATA_FILE.write_text(json.dumps(tasks, indent=2, ensure_ascii=False))

def add(title: str):
    tasks = load()
    tasks.append({"id": len(tasks) + 1, "title": title, "done": False})
    save(tasks)
    print(f"✅ Ajouté : {title}")

def list_tasks():
    tasks = load()
    if not tasks:
        print("Aucune tâche.")
        return
    for t in tasks:
        status = "✓" if t["done"] else "○"
        print(f"  [{status}] {t['id']}. {t['title']}")

def complete(task_id: int):
    tasks = load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save(tasks)
            print(f"🎉 Tâche {task_id} complétée !")
            return
    print(f"Tâche {task_id} introuvable.")

def delete(task_id: int):
    tasks = load()
    tasks = [t for t in tasks if t["id"] != task_id]
    save(tasks)
    print(f"🗑 Tâche {task_id} supprimée.")

# --- CLI ---
parser = argparse.ArgumentParser(description="Todo CLI")
sub = parser.add_subparsers(dest="cmd")

sub.add_parser("list")

p_add = sub.add_parser("add")
p_add.add_argument("title")

p_done = sub.add_parser("done")
p_done.add_argument("id", type=int)

p_del = sub.add_parser("delete")
p_del.add_argument("id", type=int)

args = parser.parse_args()

if args.cmd == "list":     list_tasks()
elif args.cmd == "add":    add(args.title)
elif args.cmd == "done":   complete(args.id)
elif args.cmd == "delete": delete(args.id)
else:                      parser.print_help()

tasks = [
    {"id": 1, "title": "Lire un livre", "done": False}
]

# save(tasks)
# print("Tâche ajoutée et sauvegardée !")
# tasks = load()
# print("Tâches chargées :", tasks)
