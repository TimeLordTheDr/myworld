from django.urls import path
from . import views


urlpatterns = [
    path("", views.main, name="main"),
    path("my_first_html/", views.my_first_html, name="my_first_html"),
    path("all/", views.all, name="all"),
    path("details/<int:id>", views.details, name="details"),
    path("create/", views.create_member, name="create_member"),
    path("edit/<int:id>/", views.edit_member, name="edit_member"),
    path("delete/<int:id>/", views.delete_member, name="delete_member"),
]


