from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class UserRole(Enum):
    ADMIN = "admin"
    EDITOR = "editor"
    VIEWER = "viewer"


@dataclass
class User:
    id: int
    username: str
    email: str
    role: UserRole = UserRole.VIEWER
    created_at: datetime = field(default_factory=datetime.now)
    is_active: bool = True

    def full_display_name(self) -> str:
        return f"{self.username} ({self.email})"

    def has_permission(self, required_role: UserRole) -> bool:
        role_hierarchy = {
            UserRole.VIEWER: 0,
            UserRole.EDITOR: 1,
            UserRole.ADMIN: 2,
        }
        return role_hierarchy[self.role] >= role_hierarchy[required_role]


@dataclass
class Article:
    id: int
    title: str
    content: str
    author: User
    published: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    tags: list[str] = field(default_factory=list)

    def word_count(self) -> int:
        return len(self.content.split())

    def summary(self, max_length: int = 100) -> str:
        if len(self.content) <= max_length:
            return self.content
        return self.content[:max_length].rsplit(" ", 1)[0] + "..."

    def publish(self) -> None:
        self.published = True
        self.updated_at = datetime.now()


@dataclass
class Comment:
    id: int
    article: Article
    author: User
    content: str
    created_at: datetime = field(default_factory=datetime.now)

    def is_by_article_author(self) -> bool:
        return self.author.id == self.article.author.id
