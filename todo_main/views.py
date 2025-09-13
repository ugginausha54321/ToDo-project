from django.http import HttpResponse
from django.shortcuts import render
from todoapp.models import Task
def home(request):
    tasks=Task.objects.filter(is_completed=False).order_by('-updated_at')
    completed_tasks=Task.objects.filter(is_completed=True).order_by('-updated_at')
    context = {
        'tasks': tasks,
        'completed_tasks': completed_tasks,
    }
    return render(request, 'home.html', context)


def addTask(request):
    if request.method == "POST":
        task_name = request.POST.get("task")
        if task_name.strip():  # avoid empty input
           Task.objects.create(task=task_name, is_completed=False) 
    return redirect("home")