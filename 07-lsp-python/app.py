from models import Article, Comment, User, UserRole


class ArticleService:
    def __init__(self):
        self.articles: list[Article] = []
        self.comments: list[Comment] = []
        self._next_article_id = 1
        self._next_comment_id = 1

    def create_article(self, title: str, content: str, author: User) -> Article:
        if not author.has_permission(UserRole.EDITOR):
            raise PermissionError(
                f"User {author.username} does not have permission to create articles"
            )

        article = Article(
            id=self._next_article_id,
            title=title,
            content=content,
            author=author,
        )
        self._next_article_id += 1
        self.articles.append(article)
        return article

    def publish_article(self, article_id: int, user: User) -> Article:
        article = self.get_article(article_id)
        if article is None:
            raise ValueError(f"Article {article_id} not found")

        if not user.has_permission(UserRole.EDITOR):
            raise PermissionError("Insufficient permissions to publish")

        article.publish()
        return article

    def get_article(self, article_id: int) -> Article | None:
        for article in self.articles:
            if article.id == article_id:
                return article
        return None

    def get_articles_by_author(self, author: User) -> list[Article]:
        return [a for a in self.articles if a.author.id == author.id]

    def search_articles(self, query: str) -> list[Article]:
        query_lower = query.lower()
        return [
            a
            for a in self.articles
            if query_lower in a.title.lower() or query_lower in a.content.lower()
        ]

    def add_comment(
        self, article_id: int, author: User, content: str
    ) -> Comment:
        article = self.get_article(article_id)
        if article is None:
            raise ValueError(f"Article {article_id} not found")

        comment = Comment(
            id=self._next_comment_id,
            article=article,
            author=author,
            content=content,
        )
        self._next_comment_id += 1
        self.comments.append(comment)
        return comment

    def get_comments_for_article(self, article_id: int) -> list[Comment]:
        return [c for c in self.comments if c.article.id == article_id]


def main():
    admin = User(id=1, username="admin", email="admin@example.com", role=UserRole.ADMIN)
    editor = User(id=2, username="jane", email="jane@example.com", role=UserRole.EDITOR)
    viewer = User(id=3, username="bob", email="bob@example.com", role=UserRole.VIEWER)

    service = ArticleService()

    article = service.create_article(
        title="Getting Started with Neovim",
        content="Neovim is a modern text editor that builds on Vim's legacy...",
        author=editor,
    )

    service.publish_article(article.id, admin)
    service.add_comment(article.id, viewer, "Great article!")

    print(f"Article: {article.title}")
    print(f"Author: {article.author.full_display_name()}")
    print(f"Comments: {len(service.get_comments_for_article(article.id))}")


if __name__ == "__main__":
    main()
