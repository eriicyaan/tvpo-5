"""SDD: спецификация примерами (таблица входных данных и результатов)."""
import pytest
from blog import BlogPlatform

# автор, заголовок, текст, ожидаемый результат ("ok" или "ValueError")
CREATE_EXAMPLES = [
    ("Анна", "Привет", "Текст", "ok"),
    ("Анна", "я" * 100, "Текст", "ok"),
    ("Анна", "я" * 101, "Текст", "ValueError"),
    ("Анна", "", "Текст", "ValueError"),
    ("Анна", "Привет", "   ", "ValueError"),
    ("", "Привет", "Текст", "ValueError"),
]


@pytest.mark.parametrize("author,title,content,expected", CREATE_EXAMPLES)
def test_sdd_create_post_examples(author, title, content, expected):
    blog = BlogPlatform()
    if expected == "ok":
        assert blog.create_post(author, title, content).title == title
    else:
        with pytest.raises(ValueError):
            blog.create_post(author, title, content)


# число комментариев, которые добавляют -> ожидаемое число в списке
@pytest.mark.parametrize("texts,expected_count", [
    ([], 0), (["Раз"], 1), (["Раз", "Два", "Три"], 3), (["Раз", ""], 1),
])
def test_sdd_comment_count_examples(texts, expected_count):
    blog = BlogPlatform()
    post = blog.create_post("Анна", "Пост", "Текст")
    for t in texts:
        try:
            blog.add_comment(post.id, "Борис", t)
        except ValueError:
            pass
    assert len(blog.get_comments(post.id)) == expected_count
