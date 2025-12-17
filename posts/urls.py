from django.urls import path
from .views import home,add_comment,create_post

urlpatterns = [
    path("", home, name="home"),
    path("create/", create_post, name="create_post"),
    path("comment/<int:post_id>/", add_comment, name="add_comment"),
]