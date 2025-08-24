import csv
import os
DATA_FILE = "data/tasks.csv"

def load_csv():
    """"Load taskd from CSV into a list of dicts."""
    tasks=[]
    if not os.path.exists(DATA_FILE):
        return tasks
    with open(DATA_FILE,newline="",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            tasks.append({
                "id":row["id"],
                "description":row["description"],
                "priority": int(row["priority"])
            })
        return tasks
def save_csv(tasks):
    os.makedirs("data",exist_ok=True)
    with open(DATA_FILE,"w",newline="",encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id","description","priority"])
        writer.writeheader()
        for task in tasks:
            writer.writerow({"id":task,"description":task.description,"priority":task.priority})