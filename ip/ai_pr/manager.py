from datetime import datetime
from storage import CsvStorage
from models import Task, from_csv_dict

class TaskManager:
    def __init__(self) -> None:
        self.storage = CsvStorage()
        self.tasks = self.storage.load()

    def add_task(self, title, due_raw) -> Task:
        dt = datetime.strptime(due_raw.strip(), "%Y-%m-%d %H:%M")
        task = Task(title=title.strip(), due_at=dt)
        self.tasks.append(task)
        self.persist()
        return task

    def list_tasks(self, include_done: bool = True):
        items = []
        for t in self.tasks:
            if t.done and include_done:
                items.append(t)
            if not t.done:
                items.append(t)
        
        return items
    
    def mark_done(self, task_id: str):
        for t in self.tasks:
            if t.id == task_id:
                t.mark_done()
                self.persist()
                return True
        return False
    
    def delete_task(self, task_id):
        before = len(self.tasks)
        self.tasks = [t for t in self.tasks if t.id != task_id]
        changed = len(self.tasks) != before
        if changed:
            self.persist()
        return changed

    def persist(self):
        self.storage.save(self.tasks)

