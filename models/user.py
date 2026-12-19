class Person:
    # keep the details shared by all people
    def __init__(self, name, email):
        self.name = name
        self.email = email


class User(Person):

    # count created users
    user_count = 0

    def __init__(self, user_id, name, email=""):
        super().__init__(name, email)

        self.user_id = user_id
        self.projects = []

        User.user_count += 1

    # return the user name
    @property
    def name(self):
        return self._name

    # make sure the user name is not empty
    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")

        self._name = value

    # link a project to the user
    def add_project(self, project_id):
        self.projects.append(project_id)

    # build a user from saved data
    @classmethod
    def from_dict(cls, data):
        user = cls(
            data["user_id"],
            data["name"],
            data.get("email", "")
        )

        user.projects = data.get("projects", [])

        return user

    # prepare user details for json
    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "projects": self.projects
        }

    def __str__(self):
        return f"{self.name} ({self.email})"

 