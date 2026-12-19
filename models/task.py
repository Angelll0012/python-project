class Task:
    # store a task and its related user ids
    def __init__(self, task_id, title, project_id):
        self.task_id = task_id
        self.title = title
        self.project_id = project_id
        self.status = "Pending"
        self.contributors = []

    # mark the task as complete
    def mark_complete(self):
        self.status = "Completed"

    # add a contributor only once
    def add_contributor(self, user_id):
        if user_id not in self.contributors:
            self.contributors.append(user_id)

    # prepare task details for json
    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "project_id": self.project_id,
            "status": self.status,
            "contributors": self.contributors
        }

 