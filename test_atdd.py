"""ATDD: приёмочные тесты сценариев публикации и редактирования."""
from blog import BlogPlatform


def test_atdd_author_publishes_post_and_it_appears_in_list():
    blog = BlogPlatform()
    blog.create_post("Анна", "Мой первый пост", "Всем привет")
    titles = [p.title for p in blog.list_posts()]
    assert "Мой первый пост" in titles


def test_atdd_author_edits_post_and_changes_are_saved():
    blog = BlogPlatform()
    post = blog.create_post("Анна", "Черновик", "Старый текст")
    blog.edit_post(post.id, title="Готовый пост", content="Новый текст")
    saved = blog.get_post(post.id)
    assert (saved.title, saved.content) == ("Готовый пост", "Новый текст")
    assert saved.updated_at >= saved.created_at


def test_atdd_reader_comments_post_and_author_sees_comment():
    blog = BlogPlatform()
    post = blog.create_post("Анна", "Пост", "Текст")
    blog.add_comment(post.id, "Борис", "Спасибо за пост")
    assert [c.text for c in blog.get_comments(post.id)] == ["Спасибо за пост"]


def test_atdd_deleted_post_disappears_from_list():
    blog = BlogPlatform()
    post = blog.create_post("Анна", "Пост", "Текст")
    blog.delete_post(post.id)
    assert blog.list_posts() == []


def test_atdd_post_with_empty_title_is_not_published():
    blog = BlogPlatform()
    try:
        blog.create_post("Анна", "", "Текст")
    except ValueError:
        pass
    assert blog.list_posts() == []
