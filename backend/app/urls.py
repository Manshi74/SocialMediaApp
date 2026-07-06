from django.urls import path
from . import views
from .api_views import posts_api

urlpatterns = [

    path('', views.home_view, name='home'),

    path(
        'register/',
        views.register_view,
        name='register'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    path(
        'create-post/',
        views.create_post,
        name='create_post'
    ),

    path(
        'comment/<int:post_id>/',
        views.add_comment,
        name='add_comment'
    ),

    path(
        'like/<int:post_id>/',
        views.like_post,
        name='like_post'
    ),

    path(
        'profile/<int:user_id>/',
        views.profile_view,
        name='profile'
    ),

    path(
        'follow/<int:user_id>/',
        views.follow_user,
        name='follow_user'
    ),

    path(
        'edit-profile/',
        views.edit_profile,
        name='edit_profile'
    ),

    path(
        'delete-post/<int:post_id>/',
        views.delete_post,
        name='delete_post'
    ),

    path(
        'edit-post/<int:post_id>/',
        views.edit_post,
        name='edit_post'
    ),

    path(
        'search/',
        views.search_users,
        name='search_users'
    ),

    path(
        'discover/',
        views.discover_users,
        name='discover_users'
    ),

    path(
    'notifications/',
    views.notifications_view,
    name='notifications'
    ),

    path(
    'api/posts/',
    posts_api,
    name='posts_api'
),
]