from multiprocessing import context
from pickle import NONE
from django.shortcuts import render, redirect
from todolist.models import Task
from todolist.forms import Taskform
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required


# Create your views here.


def homepage(request):
    context = {}
    return render(request, "main.html", context)


# Todolist Views


@login_required
def todolist(request):
    if request.method == "POST":
        form_data = Taskform(request.POST or NONE)
        if form_data.is_valid():
            instance = form_data.save(commit=False)
            instance.owner = request.user
            instance.save()
            messages.success(request, "Task Added Successfully")
            return redirect("todolist")

        messages.error(request, "Something Went Wrong")

    all_tasks = Task.objects.filter(owner=request.user)
    paginator = Paginator(all_tasks, 6)
    page = request.GET.get("page")

    all_tasks = paginator.get_page(page)

    context = {"page": "todolist", "all_tasks": all_tasks}
    return render(request, "todolist.html", context)


def delete_task(request, task_id):
    task_obj = Task.objects.get(id=task_id)
    if task_obj.owner == request.user:
        task_obj.delete()
        messages.success(request, f"Task = {task_obj.task} Deleted.")
    else:
        messages.error(request, "You're not allowed to change this status.")

    return redirect("todolist")


@login_required
def edit_task(request, task_id):
    task_obj = Task.objects.get(id=task_id)
    if request.method == "POST":
        form_data = Taskform(request.POST or NONE, instance=task_obj)
        if form_data.is_valid():
            form_data.save()
            messages.success(request, "Task Updated Successfully")
            return redirect("todolist")
        messages.success(request, "Error Encountered in Task Updation !!!")

    context = {"task_obj": task_obj}
    return render(request, "edit.html", context)


def complete_task(request, task_id):
    task_obj = Task.objects.get(id=task_id)
    if task_obj.owner == request.user:
        task_obj.is_completed = True
        task_obj.save()
        messages.success(request, "Status Changed.")
    else:
        messages.error(request, "You're not allowed to change this status.")

    return redirect("todolist")


def pending_task(request, task_id):
    task_obj = Task.objects.get(id=task_id)
    if task_obj.owner == request.user:
        task_obj.is_completed = False
        task_obj.save()
        messages.success(request, "Status Changed.")
    else:
        messages.error(request, "You're not allowed to change this status.")

    return redirect("todolist")


# Contact Views
def contact(request):
    context = {"page": "Contact"}
    return render(request, "contact.html", context)


def about(request):
    context = {"page": "About"}
    return render(request, "about.html", context)
