from pathlib import Path
import csv
from models import Task, from_csv_dict


HEADERS = ["id", "title", "due_at", "done", "created_at"]


class CsvStorage:
    def __init__(self, path="tasks.csv"):
        self.path = Path(path)

    def load(self):
        if not self.path.exists():
            return []
        tasks= []
        with self.path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # ignoruj wiersze niekompletne
                if not row.get("title"):
                    continue
                tasks.append(from_csv_dict(row))

        return tasks

    def save(self, tasks) -> None:
        try:
            with self.path.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=HEADERS)
                writer.writeheader()
                for t in tasks:
                    writer.writerow(t.to_csv_dict())
        except Exception as e:
            print(f"⚠️  Nie udało się zapisać pliku CSV: {e}")


