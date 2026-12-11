from blog import BlogPlatform

blog = BlogPlatform()
post = blog.create_post("Анна", "Первый пост", "Привет, мир!")
print(f"Создан пост #{post.id}: {post.title}")
blog.edit_post(post.id, content="Привет, блог!")
print(f"Текст после правки: {blog.get_post(post.id).content}")
comment = blog.add_comment(post.id, "Борис", "Отличный пост")
print(f"Комментарий #{comment.id} от {comment.author}")
print(f"Комментариев: {len(blog.get_comments(post.id))}")
blog.delete_post(post.id)
print(f"Постов после удаления: {len(blog.list_posts())}")
