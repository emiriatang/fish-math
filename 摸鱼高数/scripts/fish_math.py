import json, random, sys, os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(SCRIPT_DIR, "math.json")

with open(DATA_PATH, "r", encoding="utf-8") as f:
    BANK = json.load(f)

def random_question(category=None):
    pool = [q for q in BANK if not category or q["c"] == category]
    return random.choice(pool) if pool else None

def get_by_id(qid):
    for q in BANK:
        if q["id"] == qid:
            return q
    return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: fish_math.py random [category] | fish_math.py get <id>")
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "random":
        cat = sys.argv[2] if len(sys.argv) > 2 else None
        q = random_question(cat)
        print(json.dumps(q, ensure_ascii=False) if q else "null")
    elif cmd == "get":
        qid = int(sys.argv[2])
        q = get_by_id(qid)
        print(json.dumps(q, ensure_ascii=False) if q else "null")
    elif cmd == "count":
        print(len(BANK))
