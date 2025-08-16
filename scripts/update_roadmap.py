import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / 'roadmap.json'


def load():
    with open(ROADMAP, 'r', encoding='utf-8') as f:
        return json.load(f)


def save(data):
    with open(ROADMAP, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def show():
    data = load()
    for t in data:
        print(f"{t['id']:5}  {t['status']:10}  {t['title']}")


def next_task():
    data = load()
    todos = [t for t in data if t['status'] == 'TODO']
    if not todos:
        print('No TODO tasks')
        return
    # Pick by priority then numeric ID
    todos.sort(key=lambda x: (x['priority'], list(map(int, x['id'].split('.')))))
    t = todos[0]
    print(f"NEXT: {t['id']} - {t['title']} (est {t.get('estimate_hours','?')}h)")


def mark(task_id):
    data = load()
    for t in data:
        if t['id'] == task_id:
            if t['status'] == 'DONE':
                print(f"{task_id} already DONE")
                return
            t['status'] = 'DONE'
            save(data)
            print(f"Marked {task_id} DONE")
            return
    print(f"Task {task_id} not found")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: update_roadmap.py show|next|mark <id>')
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == 'show':
        show()
    elif cmd == 'next':
        next_task()
    elif cmd == 'mark' and len(sys.argv) == 3:
        mark(sys.argv[2])
    else:
        print('Unknown command')
