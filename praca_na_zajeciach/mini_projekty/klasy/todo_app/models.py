from datetime import datetime
from uuid import uuid4


class Task:
    def __init__(self, title, due_at, id=None, done=False, created_at=None):
        self.title = str(title)
        self.due_at = due_at
        self.done = bool(done)
        self.id = id or str(uuid4())
        self.created_at = created_at or datetime.utcnow()
    
    def mark_done(self):
        self.done = True
    
    def human_row(self):
        return f"[{self.id}] Done: {self.done} {self.title} (termin: {self.due_at})"

    def to_csv_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "due_at": self.due_at,
            "done": "1" if self.done else "0",
            "created_at": self.created_at
        }

def from_csv_dict(row):
    id_ = row["id"]
    title = row["title"]
    due_at_str = row["due_at"]
    done_str = row["done"]
    created_at_str = row["created_at"]


    due_at = datetime.fromisoformat(due_at_str) if due_at_str else datetime.utcnow()
    done = done_str == "1"
    created_at = datetime.fromisoformat(created_at_str)
    return Task(title=title, due_at=due_at, done=done, id=id_, created_at=created_at)


