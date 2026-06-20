from django.db import models

from abc import ABC, abstractmethod

class BaseEntity(ABC):
    @abstractmethod
    def validate(self):
        pass

    def to_dict(self):
        return {
            key: value
            for key, value in self.__dict__.items()
        }


class Reporter(BaseEntity):
    Allowed_Teams = [
        "frontend",
        "backend",
        "devops",
        "qa",
    ]

    def __init__(self, id, name, email, team):
        self.id = id
        self.name = name
        self.email = email
        self.team = team

    def validate(self):
        if not self.name:
            raise ValueError("Name cannot be empty")

        if "@" not in self.email:
            raise ValueError("Invalid email")
        
        if self.team not in self.Allowed_Teams:
            raise ValueError(f"Team must be one of {self.Allowed_Teams}")
        



class Issue(BaseEntity):
    ALLOWED_STATUS = [
        "open",
        "in_progress",
        "resolved",
        "closed",
    ]

    ALLOWED_PRIORITY = [
        "low",
        "medium",
        "high",
        "critical",
    ]

    def __init__(self, id, title, description, status, priority, reporter):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter = reporter

    def validate(self):
        if not self.title:
            raise ValueError("Title cannot be empty")

        if self.status not in self.ALLOWED_STATUS:
            raise ValueError(f"Status must be one of {self.ALLOWED_STATUS}")

        if self.priority not in self.ALLOWED_PRIORITY:
            raise ValueError(f"Priority must be one of {self.ALLOWED_PRIORITY}")

        
    def describe(self):
        return f"{self.title} [{self.priority}]"
    
class CriticalIssue(Issue):
   
    def describe(self):
        return f"[URGENT] {self.title} — needs immediate attention"
    
class LowPriorityIssue(Issue):
   
    def describe(self):
        return f"{self.title} — low priority, handle when free"