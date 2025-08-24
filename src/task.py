class Task:
    def __init__(self,task_id,description,priority):
        self.id=task_id
        self.description=description
        self.priority=priority
    def __repr__(self):
        priorities={1:"High",2:"Medium",3:"Low"}
        return f"[{self.id}] {self.description} (Priority: {priorities[self.priority]})"