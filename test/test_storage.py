import json
from todo_app.todo import storage


def test_save_tasks(tmp_path, monkeypatch):
    file_path = tmp_path / "tasks.json"

    # Temporarily change the storage file location
    monkeypatch.setattr(storage, "DATA_FILE", str(file_path))

    tasks = [
        {"title": "Learn pytest", "completed": False}
    ]

    storage.save_tasks(tasks)

    with open(file_path, "r", encoding="utf-8") as file:
        saved_tasks = json.load(file)

    assert saved_tasks == tasks

def test_load_tasks(tmp_path, monkeypatch):
    file_path = tmp_path / "tasks.json"

    monkeypatch.setattr(storage, "DATA_FILE", str(file_path))

    tasks = [
        {"title": "Learn Python", "completed": False},
        {"title": "Practise pytest", "completed": True}
    ]

    storage.save_tasks(tasks)

    loaded_tasks = storage.load_tasks()

    assert loaded_tasks == tasks

def test_load_tasks_missing_file(tmp_path, monkeypatch):
    file_path = tmp_path / "missing_tasks.json"

    monkeypatch.setattr(storage, "DATA_FILE", str(file_path))

    loaded_tasks = storage.load_tasks()

    assert loaded_tasks == []

def test_load_tasks_invalid_json(tmp_path, monkeypatch, capsys):
    file_path = tmp_path / "tasks.json"

    # Create a file containing invalid JSON
    file_path.write_text("{ invalid json", encoding="utf-8")

    monkeypatch.setattr(storage, "DATA_FILE", str(file_path))

    loaded_tasks = storage.load_tasks()

    assert loaded_tasks == []

    # Capture and check the warning printed by the function
    captured = capsys.readouterr()
    assert "Saved task file is invalid" in captured.out



def test_save_empty_task_list(tmp_path, monkeypatch):
    file_path = tmp_path / "tasks.json"

    monkeypatch.setattr(storage, "DATA_FILE", str(file_path))

    storage.save_tasks([])

    loaded_tasks = storage.load_tasks()

    assert loaded_tasks == []
