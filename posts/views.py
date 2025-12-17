from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from .models import Post, Comment


def home(request):
    posts = (
        Post.objects
        .select_related("poster")
        .prefetch_related("comments__commenter")
        .order_by("-created_at")
    )

    return render(request, "posts/home.html", {
        "posts": posts
    })


@login_required
def create_post(request):
    # Only admin or editor can create posts
    if not request.user.can_post():
        return HttpResponseForbidden("You are not allowed to create posts.")

    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        if title and content:
            Post.objects.create(
                title=title,
                content=content,
                poster=request.user
            )
            return redirect("home")

    return render(request, "posts/create_post.html")


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if not request.user.can_comment():
        return HttpResponseForbidden("You are not allowed to comment.")

    if request.method == "POST":
        content = request.POST.get("content")
        if content:
            Comment.objects.create(
                post=post,
                commenter=request.user,
                content=content
            )

    return redirect("home")
