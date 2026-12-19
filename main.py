import argparse
import json
import logging
import os
import sys

from models.project import Project
from models.task import Task
from models.user import User
from utils.storage import load_data, save_data


# set up logging for normal and debug runs
def configure_logging(debug_enabled):
    if not debug_enabled:
        logging.basicConfig(level=logging.WARNING)
        return
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename="logs/cli.log",
        level=logging.DEBUG,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


# find the next unused id
def next_id(items, key):
    return max((item[key] for item in items), default=0) + 1


# collect the details and save a linked user, project, and task
def main(argv=None):
    # accept the optional debug flag
    parser = argparse.ArgumentParser(
        description="Create a user, project, and task."
    )
    parser.add_argument("--debug", action="store_true", help="Enable debug logging.")
    args = parser.parse_args(argv)
    configure_logging(args.debug)

    # ask for the information needed to create each record
    try:
        name = input("User name: ").strip()
        email = input("Email (optional): ").strip()
        project_title = input("Project title: ").strip()
        description = input("Project description (optional): ").strip()
        due_date = input("Project due date (optional): ").strip()
        task_title = input("Task title: ").strip()
        contributor_input = input(
            "Contributor user IDs, separated by commas (optional): "
        ).strip()
    except EOFError:
        print("Please enter a user, project, and task.", file=sys.stderr)
        return 1

    # require the main names before saving anything
    if not name or not project_title or not task_title:
        print("User name, project title, and task title cannot be empty.", file=sys.stderr)
        return 1

    # convert the contributor ids from text to numbers
    try:
        contributor_ids = [
            int(user_id.strip())
            for user_id in contributor_input.split(",")
            if user_id.strip()
        ]
    except ValueError:
        print("Contributor IDs must be numbers separated by commas.", file=sys.stderr)
        return 1

    # load existing records and prepare their lists
    data = load_data()
    users = data.setdefault("users", [])
    projects = data.setdefault("projects", [])
    tasks = data.setdefault("tasks", [])

    # create the records and connect their ids
    user = User(next_id(users, "user_id"), name, email)
    project = Project(
        next_id(projects, "project_id"),
        project_title,
        user.user_id,
        description,
        due_date,
    )
    task = Task(next_id(tasks, "task_id"), task_title, project.project_id)

    # make sure every contributor id belongs to a user
    known_user_ids = {existing_user["user_id"] for existing_user in users}
    known_user_ids.add(user.user_id)
    unknown_ids = [
        contributor_id
        for contributor_id in contributor_ids
        if contributor_id not in known_user_ids
    ]
    if unknown_ids:
        print(
            f"Contributor user IDs not found: {', '.join(map(str, unknown_ids))}",
            file=sys.stderr,
        )
        return 1

    # connect the user, project, and task
    user.add_project(project.project_id)
    project.add_task(task.task_id)
    for contributor_id in contributor_ids:
        task.add_contributor(contributor_id)
    users.append(user.to_dict())
    projects.append(project.to_dict())
    tasks.append(task.to_dict())

    # save the updated data
    save_data(data)

    # show the saved records
    print(f"\nUser ID: {user.user_id} | {user.name} ({user.email})")
    print(f"Project ID: {project.project_id} | {project.title}")
    print(f"Task ID: {task.task_id} | {task.title} ({task.status})")
    print("\nUpdated JSON:")
    print(json.dumps(data, indent=4))
    return 0


if __name__ == "__main__":
    sys.exit(main())






