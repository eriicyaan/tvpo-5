"""Блог-платформа (вариант 20, ПР №3): посты и комментарии в памяти."""
from dataclasses import dataclass, field
from datetime import datetime

MAX_TITLE_LENGTH = 100


class PostNotFoundError(Exception):
    """Пост с указанным идентификатором не найден."""


class CommentNotFoundError(Exception):
    """Комментарий с указанным идентификатором не найден."""


@dataclass
class Comment:
    id: int
    author: str
    text: str
    created_at: datetime


@dataclass
class Post:
    id: int
    author: str
    title: str
    content: str
    created_at: datetime
    updated_at: datetime
    comments: list = field(default_factory=list)


def _clean(value, name):
    """Убирает пробелы по краям; пустое значение недопустимо."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Поле «{name}» не может быть пустым")
    return value.strip()


class BlogPlatform:
    def __init__(self):
        self._posts = {}
        self._next_post_id = 1
        self._next_comment_id = 1

    # ---- посты ----
    def create_post(self, author, title, content):
        author = _clean(author, "автор")
        title = _clean(title, "заголовок")
        content = _clean(content, "текст")
        if len(title) > MAX_TITLE_LENGTH:
            raise ValueError(f"Заголовок длиннее {MAX_TITLE_LENGTH} символов")
        now = datetime.now()
        post = Post(self._next_post_id, author, title, content, now, now)
        self._posts[post.id] = post
        self._next_post_id += 1
        return post

    def get_post(self, post_id):
        if post_id not in self._posts:
            raise PostNotFoundError(f"Пост {post_id} не найден")
        return self._posts[post_id]

    def list_posts(self):
        return [self._posts[i] for i in sorted(self._posts)]

    def edit_post(self, post_id, title=None, content=None):
        post = self.get_post(post_id)
        if title is None and content is None:
            raise ValueError("Нужно указать новый заголовок или текст")
        if title is not None:
            title = _clean(title, "заголовок")
            if len(title) > MAX_TITLE_LENGTH:
                raise ValueError(f"Заголовок длиннее {MAX_TITLE_LENGTH} символов")
        if content is not None:
            content = _clean(content, "текст")
        if title is not None:
            post.title = title
        if content is not None:
            post.content = content
        post.updated_at = datetime.now()
        return post

    def delete_post(self, post_id):
        self.get_post(post_id)
        del self._posts[post_id]

    # ---- комментарии ----
    def add_comment(self, post_id, author, text):
        post = self.get_post(post_id)
        author = _clean(author, "автор")
        text = _clean(text, "текст комментария")
        comment = Comment(self._next_comment_id, author, text, datetime.now())
        post.comments.append(comment)
        self._next_comment_id += 1
        return comment

    def get_comments(self, post_id):
        return list(self.get_post(post_id).comments)

    def delete_comment(self, post_id, comment_id):
        post = self.get_post(post_id)
        for c in post.comments:
            if c.id == comment_id:
                post.comments.remove(c)
                return
        raise CommentNotFoundError(f"Комментарий {comment_id} не найден")
