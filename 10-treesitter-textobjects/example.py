"""Module for managing a task queue system."""

from datetime import datetime, timedelta
from typing import Callable, Optional


class Priority:
    LOW = 0
    MEDIUM = 1
    HIGH = 2
    CRITICAL = 3

    @staticmethod
    def label(level: int) -> str:
        labels = {0: "Low", 1: "Medium", 2: "High", 3: "Critical"}
        return labels.get(level, "Unknown")

    @staticmethod
    def from_string(text: str) -> int:
        mapping = {"low": 0, "medium": 1, "high": 2, "critical": 3}
        return mapping.get(text.lower(), 0)


class Task:
    def __init__(self, name: str, priority: int = Priority.MEDIUM,
                 due_date: Optional[datetime] = None):
        self.name = name
        self.priority = priority
        self.due_date = due_date
        self.created_at = datetime.now()
        self.completed = False
        self.subtasks: list["Task"] = []

    def complete(self) -> None:
        self.completed = True
        for subtask in self.subtasks:
            if not subtask.completed:
                subtask.complete()

    def add_subtask(self, name: str, priority: Optional[int] = None) -> "Task":
        subtask = Task(
            name=name,
            priority=priority if priority is not None else self.priority,
            due_date=self.due_date,
        )
        self.subtasks.append(subtask)
        return subtask

    def is_overdue(self) -> bool:
        if self.due_date is None:
            return False
        if self.completed:
            return False
        return datetime.now() > self.due_date

    def time_remaining(self) -> Optional[timedelta]:
        if self.due_date is None:
            return None
        return self.due_date - datetime.now()

    def __repr__(self) -> str:
        status = "done" if self.completed else "pending"
        return f"Task({self.name!r}, priority={self.priority}, {status})"


class TaskQueue:
    def __init__(self, name: str):
        self.name = name
        self.tasks: list[Task] = []
        self.completed: list[Task] = []
        self.observers: list[Callable] = []

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)
        self.tasks.sort(key=lambda t: t.priority, reverse=True)
        self._notify_observers("added", task)

    def complete_task(self, task_name: str) -> Optional[Task]:
        for i, task in enumerate(self.tasks):
            if task.name == task_name:
                task.complete()
                self.completed.append(self.tasks.pop(i))
                self._notify_observers("completed", task)
                return task
        return None

    def get_overdue(self) -> list[Task]:
        overdue = []
        for task in self.tasks:
            if task.is_overdue():
                overdue.append(task)
        return overdue

    def get_by_priority(self, priority: int) -> list[Task]:
        return [t for t in self.tasks if t.priority == priority]

    def add_observer(self, callback: Callable) -> None:
        self.observers.append(callback)

    def _notify_observers(self, event: str, task: Task) -> None:
        for observer in self.observers:
            observer(event, task)

    def summary(self) -> dict:
        total = len(self.tasks) + len(self.completed)
        return {
            "queue_name": self.name,
            "pending": len(self.tasks),
            "completed": len(self.completed),
            "total": total,
            "overdue": len(self.get_overdue()),
            "completion_rate": len(self.completed) / total if total > 0 else 0,
        }

    def __len__(self) -> int:
        return len(self.tasks)


def create_sample_queue() -> TaskQueue:
    queue = TaskQueue("Sprint 42")

    urgent = Task("Fix login bug", Priority.CRITICAL,
                   datetime.now() + timedelta(hours=4))
    urgent.add_subtask("Reproduce the issue")
    urgent.add_subtask("Write failing test")
    urgent.add_subtask("Fix the bug")
    urgent.add_subtask("Verify fix")

    feature = Task("Add dark mode", Priority.HIGH,
                    datetime.now() + timedelta(days=3))
    feature.add_subtask("Design color palette")
    feature.add_subtask("Update CSS variables")
    feature.add_subtask("Add toggle component")

    docs = Task("Update API docs", Priority.LOW,
                 datetime.now() + timedelta(days=7))

    queue.add_task(urgent)
    queue.add_task(feature)
    queue.add_task(docs)

    return queue


def process_queue(queue: TaskQueue, max_items: int = 5) -> list[Task]:
    processed = []
    for task in queue.tasks[:max_items]:
        if task.priority >= Priority.HIGH:
            print(f"Processing high-priority: {task.name}")
            processed.append(task)
        elif task.is_overdue():
            print(f"Processing overdue: {task.name}")
            processed.append(task)
        else:
            print(f"Skipping: {task.name}")
    return processed


def generate_report(queue: TaskQueue) -> str:
    lines = [f"=== Report for {queue.name} ==="]
    summary = queue.summary()
    for key, value in summary.items():
        lines.append(f"  {key}: {value}")

    if queue.get_overdue():
        lines.append("\nOverdue tasks:")
        for task in queue.get_overdue():
            lines.append(f"  - {task.name} (priority: {Priority.label(task.priority)})")

    return "\n".join(lines)
