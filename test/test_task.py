from todo_app.task import Task

def test_create_task():
    task = Task("Learn Python")

    assert task.title == "Learn Python"
    assert task.completed is False

def test_mark_completed():
    task = Task("Learn Python")

    task.mark_completed()

    assert task.completed is True

def test_task_output():
    task = Task("Learn pytest")

    result = task.output()

    assert result == "Task: Learn pytest, Status: Not Completed"

def test_task_to_dict():
    task = Task("Practise Python")
    task.mark_completed()

    result = task.to_dict()

    assert result == {
        "title": "Practise Python",
        "completed": True
    }

def test_task_from_dict():
    data = {
        "title": "Learn testing",
        "completed": True
    }

    task = Task.from_dict(data)

    assert task.title == "Learn testing"
    assert task.completed is True