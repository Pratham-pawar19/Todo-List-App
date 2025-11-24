"""
URL configuration for TodoManager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.homepage, name="homepage"),
    #
    path("todolist/", views.todolist, name="todolist"),
    path("delete_task/<task_id>", views.delete_task, name="delete_task"),
    path("edit_task/<task_id>", views.edit_task, name="edit_task"),
    path("complete_task/<task_id>", views.complete_task, name="complete_task"),
    path("pending_task/<task_id>", views.pending_task, name="pending_task"),
    path("contact/", views.contact, name="contact"),
    path("about/", views.about, name="about"),
]
