from behave import given, when, then
from blog import BlogPlatform


@given('создан пост "{title}" с текстом "{content}"')
def step_create(context, title, content):
    context.blog = BlogPlatform()
    context.post = context.blog.create_post("Анна", title, content)


@when('я меняю текст поста на "{content}"')
def step_edit(context, content):
    context.blog.edit_post(context.post.id, content=content)


@then('текст поста равен "{content}"')
def step_check_text(context, content):
    assert context.blog.get_post(context.post.id).content == content


@when('читатель "{author}" оставляет комментарий "{text}"')
def step_comment(context, author, text):
    context.blog.add_comment(context.post.id, author, text)


@then('у поста {n:d} комментарий')
def step_check_comments(context, n):
    assert len(context.blog.get_comments(context.post.id)) == n


@when('я удаляю пост')
def step_delete(context):
    context.blog.delete_post(context.post.id)


@then('в блоге нет постов')
def step_no_posts(context):
    assert context.blog.list_posts() == []
