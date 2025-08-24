# tests/test_task_manager.py
import os
import tempfile
import pytest

from src.manager import TaskManager
from src.task import Task
from src import utils


@pytest.fixture
def temp_csv(monkeypatch):
    """Fixture to use a temporary CSV file for tests."""
    tmp_file = tempfile.NamedTemporaryFile(delete=False)
    tmp_file.close()

    # Patch utils.DATA_FILE to point to temporary file
    monkeypatch.setattr(utils, "DATA_FILE", tmp_file.name)

    yield tmp_file.name

    os.remove(tmp_file.name)


def test_add_task(temp_csv):
    manager = TaskManager()
    manager.add_task("Test task", 1)

    assert len(manager.tasks) == 1
    assert manager.tasks[0].description == "Test task"
    assert manager.tasks[0].priority == 1


def test_remove_task(temp_csv):
    manager = TaskManager()
    manager.add_task("Task to remove", 2)

    task_id = manager.tasks[0].id
    manager.remove_task(task_id)

    assert len(manager.tasks) == 0


def test_list_tasks_sorted(temp_csv, capsys):
    manager = TaskManager()
    manager.add_task("Low priority task", 3)
    manager.add_task("High priority task", 1)

    manager.list_tasks()
    captured = capsys.readouterr().out

    # Ensure High priority task comes before Low
    assert "High priority task" in captured.splitlines()[1]


def test_recommend_task(temp_csv, capsys):
    manager = TaskManager()
    manager.add_task("Finish project report", 1)
    manager.add_task("Buy groceries", 2)

    # 👇 clear "Task added" outputs so they don't interfere
    capsys.readouterr()

    manager.recommend_task("project")
    captured = capsys.readouterr().out

    assert "Finish project report" in captured
    assert "Buy groceries" not in captured
