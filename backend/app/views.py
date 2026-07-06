from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password

from .models import User, Post, Comment, Like, Follow, Notification


def home_view(request):

    if "user_id" not in request.session:

        return redirect("login")

    current_user = User.objects.get(
        id=request.session["user_id"]
    )

    notification_count = Notification.objects.filter(
        receiver=current_user,
        is_read=False
    ).count()

    posts = Post.objects.all().order_by(
        "-created_at"
    )

    comments = Comment.objects.all()

    total_users = User.objects.count()

    total_posts = Post.objects.count()

    total_comments = Comment.objects.count()

    total_likes = Like.objects.count()

    return render(
        request,
        "index.html",
        {
            "current_user": current_user,
            "posts": posts,
            "comments": comments,

            "total_users": total_users,
            "total_posts": total_posts,
            "total_comments": total_comments,
            "total_likes": total_likes,

            "notification_count": notification_count,
        }
    )
def register_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():

            messages.error(
                request,
                "Email already exists"
            )

            return redirect("register")

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists"
            )

            return redirect("register")

        User.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )

        messages.success(
            request,
            "Registration Successful"
        )

        return redirect("login")

    return render(
        request,
        "register.html"
    )


def login_view(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        try:

            user = User.objects.get(
                email=email
            )

            if check_password(
                password,
                user.password
            ):

                request.session["user_id"] = user.id

                return redirect("home")

            else:

                messages.error(
                    request,
                    "Wrong Password"
                )

        except User.DoesNotExist:

            messages.error(
                request,
                "User Not Found"
            )

    return render(
        request,
        "login.html"
    )


def logout_view(request):

    request.session.flush()

    return redirect("login")

def create_post(request):

    if "user_id" not in request.session:
        return redirect("login")

    if request.method == "POST":

        content = request.POST.get(
            "content",
            ""
        ).strip()

        if not content:

            messages.error(
                request,
                "Post cannot be empty."
            )

            return redirect("home")

        user = User.objects.get(
            id=request.session["user_id"]
        )

        Post.objects.create(
            user=user,
            content=content
        )

        messages.success(
            request,
            "Post created successfully."
        )

    return redirect("home")

def add_comment(request, post_id):

    if "user_id" not in request.session:
        return redirect("login")

    if request.method == "POST":

        text = request.POST.get(
            "text",
            ""
        ).strip()

        if not text:

            messages.error(
                request,
                "Comment cannot be empty."
            )

            return redirect("home")

        user = User.objects.get(
            id=request.session["user_id"]
        )

        post = Post.objects.get(
            id=post_id
        )

        Comment.objects.create(
            user=user,
            post=post,
            text=text
        )

    return redirect("home")

def like_post(request, post_id):

    if "user_id" not in request.session:
        return redirect("login")

    user = User.objects.get(
        id=request.session["user_id"]
    )

    post = Post.objects.get(
        id=post_id
    )

    existing_like = Like.objects.filter(
        user=user,
        post=post
    ).first()

    if existing_like:

        existing_like.delete()

    else:

        Like.objects.create(
            user=user,
            post=post
        )

        if post.user != user:

            Notification.objects.create(
                receiver=post.user,
                message=f"{user.username} liked your post."
            )

    return redirect("home")

def profile_view(request, user_id):

    if "user_id" not in request.session:

        return redirect("login")

    profile_user = User.objects.get(
        id=user_id
    )

    current_user = User.objects.get(
        id=request.session["user_id"]
        
    )

    posts = Post.objects.filter(
        user=profile_user
    ).order_by(
        "-created_at"
    )

    followers_count = Follow.objects.filter(
        following=profile_user
    ).count()

    following_count = Follow.objects.filter(
        follower=profile_user
    ).count()

    is_following = Follow.objects.filter(
        follower=current_user,
        following=profile_user
    ).exists()

    return render(
        request,
        "profile.html",
        {
            "current_user": current_user,
            "profile_user": profile_user,
            "posts": posts,
            "followers_count": followers_count,
            "following_count": following_count,
            "is_following": is_following
        }
    )

def follow_user(request, user_id):

    if "user_id" not in request.session:
        return redirect("login")

    current_user = User.objects.get(
        id=request.session["user_id"]
    )

    target_user = User.objects.get(
        id=user_id
    )

    if current_user.id == target_user.id:

        messages.error(
            request,
            "You cannot follow yourself."
        )

        return redirect(
            "profile",
            user_id=user_id
        )

    existing_follow = Follow.objects.filter(
        follower=current_user,
        following=target_user
    ).first()

    if existing_follow:

        existing_follow.delete()

    else:

        Follow.objects.create(
            follower=current_user,
            following=target_user
        )

        Notification.objects.create(
            receiver=target_user,
            message=f"{current_user.username} started following you."
        )

    return redirect(
        "profile",
        user_id=user_id
    )

def edit_profile(request):

    if "user_id" not in request.session:

        return redirect("login")

    user = User.objects.get(
        id=request.session["user_id"]
    )

    if request.method == "POST":

        bio = request.POST.get(
            "bio"
        )

        user.bio = bio

        user.save()

        return redirect(
            "profile",
            user_id=user.id
        )

    return render(
        request,
        "edit_profile.html",
        {
            "user": user
        }
    )

def delete_post(request, post_id):

    if "user_id" not in request.session:
        return redirect("login")

    try:

        post = Post.objects.get(
            id=post_id
        )

        if post.user.id == request.session["user_id"]:

            post.delete()

            messages.success(
                request,
                "Post deleted successfully."
            )

    except Post.DoesNotExist:

        pass

    return redirect("home")


def edit_post(request, post_id):

    if "user_id" not in request.session:
        return redirect("login")

    try:

        post = Post.objects.get(
            id=post_id
        )

    except Post.DoesNotExist:

        return redirect("home")

    if post.user.id != request.session["user_id"]:

        return redirect("home")

    if request.method == "POST":

        content = request.POST.get(
            "content",
            ""
        ).strip()

        if content:

            post.content = content

            post.save()

            messages.success(
                request,
                "Post updated successfully."
            )

            return redirect("home")

    return render(
        request,
        "edit_post.html",
        {
            "post": post
        }
    )

def search_users(request):

    if "user_id" not in request.session:
        return redirect("login")

    query = request.GET.get(
        "q",
        ""
    )

    users = User.objects.filter(
        username__icontains=query
    )

    return render(
        request,
        "search.html",
        {
            "query": query,
            "users": users
        }
    )


def discover_users(request):

    if "user_id" not in request.session:
        return redirect("login")

    current_user = User.objects.get(
        id=request.session["user_id"]
    )

    users = User.objects.exclude(
        id=current_user.id
    )

    return render(
        request,
        "discover.html",
        {
            "users": users
        }
    )

def notifications_view(request):

    if "user_id" not in request.session:
        return redirect("login")

    user = User.objects.get(
        id=request.session["user_id"]
    )

    notifications = Notification.objects.filter(
        receiver=user
    ).order_by(
        "-created_at"
    )

    notifications.update(
        is_read=True
    )

    return render(
        request,
        "notifications.html",
        {
            "notifications": notifications
        }
    )
