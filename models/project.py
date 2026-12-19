class Project:

    # count created projects
    project_count = 0

    def __init__(self, project_id, title, user_id,
                 description="", due_date=""):

        self.project_id = project_id
        self.title = title
        self.user_id = user_id
        self.description = description
        self.due_date = due_date
        self.tasks = []

        Project.project_count += 1

    # return the project title
    @property
    def title(self):
        return self._title

    # make sure the project title is not empty
    @title.setter
    def title(self, value):
        if not value.strip():
            raise ValueError("Project title cannot be empty.")

        self._title = value

    # link a task to the project
    def add_task(self, task_id):
        self.tasks.append(task_id)

    # build a project from saved data
    @classmethod
    def from_dict(cls, data):
        project = cls(
            data["project_id"],
            data["title"],
            data["user_id"],
            data.get("description", ""),
            data.get("due_date", "")
        )

        project.tasks = data.get("tasks", [])

        return project

    # prepare project details for json
    def to_dict(self):
        return {
            "project_id": self.project_id,
            "title": self.title,
            "user_id": self.user_id,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": self.tasks
        }

    def __str__(self):
        return f"{self.title} - Due: {self.due_date}"
