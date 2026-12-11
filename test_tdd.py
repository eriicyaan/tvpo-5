"""TDD: юнит-тесты CRUD-операций с постами и комментариями."""
import pytest
from blog import BlogPlatform, PostNotFoundError, CommentNotFoundError, MAX_TITLE_LENGTH


@pytest.fixture
def blog():
    return BlogPlatform()


@pytest.fixture
def post(blog):
    return blog.create_post("Анна", "Заголовок", "Текст поста")


def test_create_post_returns_post_with_id(blog):
    p = blog.create_post("Анна", "Заголовок", "Текст")
    assert p.id == 1 and p.title == "Заголовок" and p.author == "Анна"


def test_create_post_ids_are_unique(blog):
    a = blog.create_post("А", "Т1", "К1")
    b = blog.create_post("А", "Т2", "К2")
    assert a.id != b.id


@pytest.mark.parametrize("author,title,content", [
    ("", "Т", "К"), ("А", "", "К"), ("А", "Т", ""), ("А", "   ", "К"),
])
def test_create_post_rejects_empty_fields(blog, author, title, content):
    with pytest.raises(ValueError):
        blog.create_post(author, title, content)


def test_create_post_rejects_too_long_title(blog):
    with pytest.raises(ValueError):
        blog.create_post("А", "я" * (MAX_TITLE_LENGTH + 1), "К")


def test_create_post_accepts_title_of_max_length(blog):
    assert blog.create_post("А", "я" * MAX_TITLE_LENGTH, "К").id == 1


def test_get_post_unknown_id_raises(blog):
    with pytest.raises(PostNotFoundError):
        blog.get_post(99)


def test_edit_post_changes_content(blog, post):
    blog.edit_post(post.id, content="Новый текст")
    assert blog.get_post(post.id).content == "Новый текст"
    assert blog.get_post(post.id).title == "Заголовок"


def test_edit_post_requires_some_change(blog, post):
    with pytest.raises(ValueError):
        blog.edit_post(post.id)


def test_edit_post_rejects_empty_title(blog, post):
    with pytest.raises(ValueError):
        blog.edit_post(post.id, title=" ")


def test_edit_unknown_post_raises(blog):
    with pytest.raises(PostNotFoundError):
        blog.edit_post(5, title="Т")


def test_delete_post_removes_it(blog, post):
    blog.delete_post(post.id)
    assert blog.list_posts() == []


def test_delete_unknown_post_raises(blog):
    with pytest.raises(PostNotFoundError):
        blog.delete_post(1)


def test_add_comment_appears_in_post(blog, post):
    c = blog.add_comment(post.id, "Борис", "Класс")
    assert c in blog.get_comments(post.id)


def test_add_comment_rejects_empty_text(blog, post):
    with pytest.raises(ValueError):
        blog.add_comment(post.id, "Борис", "")


def test_add_comment_to_unknown_post_raises(blog):
    with pytest.raises(PostNotFoundError):
        blog.add_comment(1, "Борис", "Класс")


def test_delete_comment_removes_it(blog, post):
    c = blog.add_comment(post.id, "Борис", "Класс")
    blog.delete_comment(post.id, c.id)
    assert blog.get_comments(post.id) == []


def test_delete_unknown_comment_raises(blog, post):
    with pytest.raises(CommentNotFoundError):
        blog.delete_comment(post.id, 42)


def test_deleting_post_removes_its_comments(blog, post):
    blog.add_comment(post.id, "Борис", "Класс")
    blog.delete_post(post.id)
    with pytest.raises(PostNotFoundError):
        blog.get_comments(post.id)
