class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

    def mark_completed(self):
        self.completed = True

    def output(self):
        status = "Completed" if self.completed else "Not Completed"
        return f"Task: {self.title}, Status: {status}"  

    def to_dict(self):
        return {
            "title": self.title,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        task = cls(data["title"])
        task.completed = data["completed"]
        return task
