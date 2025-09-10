from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required
from datetime import datetime

current_datetime=datetime.now().strftime('%Y-%m-%dT%H:%M')
def home(request):
    
    return render(request, 'home.html')

@login_required(login_url='home')   
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST,request.FILES)
        if form.is_valid():
            Task=form.save(commit=False)
            Task.user=request.user
            Task.save()
            form.save()
            return redirect('viewall')
    else:
        form = TaskForm(initial={'user':request.user})
        # form=TaskForm

    context = {
        'current_datetime': datetime.now().strftime('%Y-%m-%dT%H:%M'),
        'form': form
    }
    return render(request, 'add_task.html',context)

@login_required(login_url='home')   
def viewall(request):
    completed_tasks = Task.objects.filter(user=request.user,status=True)
    incomplete_tasks = Task.objects.filter(user=request.user,status=False)
    return render(request, 'viewalltask.html', {
        'completed_tasks': completed_tasks,
        'incomplete_tasks': incomplete_tasks,
})

@login_required(login_url='home')   
def update(request,task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        form = TaskForm(request.POST, request.FILES,instance=task)
        if form.is_valid():
            form.save()
            return redirect('viewall')
    else:
        form = TaskForm(instance=task)
        update_datetime=task. endline_date.strftime('%Y-%m-%dT%H:%M')
        # context={
        #     'update_datetime':update_datetime,
        #     'current_datetime':current_datetime,
        #     'form':form
        # }
        update_datetime = task.endline_date.strftime('%Y-%m-%dT%H:%M') if task.endline_date else datetime.now().strftime('%Y-%m-%dT%H:%M')

        context = {
        'update_datetime': update_datetime,
        'current_datetime': datetime.now().strftime('%Y-%m-%dT%H:%M'),
        'form': form
    }
    return render(request, 'update.html', context)

@login_required(login_url='home')   
def task_delete(request,task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('viewall')

# def submit_task(request):
    # For now, just redirect to 'viewall' page or any other page you want
    # return redirect('viewall')
    # pass



# Create your views here.
# from django.shortcuts import render, redirect, get_object_or_404
# from .models import Task
# from .forms import TaskForm
# from datetime import datetime
# from django.contrib.auth.decorators import login_required

# current_datetime=datetime.now().strftime('%Y-%m-%dT%H:%M')
# @login_required
# def home(request):
    
#     return render(request, 'home.html')

# @login_required
# def add_task(request):
#     if request.method == 'POST':
#         form = TaskForm(request.POST,request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('viewall')  # Redirect to the page that lists tasks
#     else:
#         form = TaskForm()
#         context={
#             'current_datetime':current_datetime,
#              'form':form
#         }
#     #     context = {
#     #     'current_datetime': datetime.now().strftime('%Y-%m-%dT%H:%M'),
#     #     'form': form
#     # }

#     return render(request, 'add_task.html',context)

# @login_required
# def viewall(request):
#     completed_tasks = Task.objects.filter(status=True)
#     incomplete_tasks = Task.objects.filter(status=False)
#     return render(request, 'viewalltask.html', {
#         'completed_tasks': completed_tasks,
#         'incomplete_tasks': incomplete_tasks,
# })

# @login_required
# def update(request, task_id):
#     task = get_object_or_404(Task, id=task_id)
#     if request.method == 'POST':
#         form = TaskForm(request.POST, request.FILES,instance=task)
#         if form.is_valid():
#             form.save()
#             return redirect('viewall')
#     else:
#         form = TaskForm(instance=task)
#         update_datetime=task. endline_date.strftime('%Y-%m-%dT%H:%M')

#         update_datetime = task.endline_date.strftime('%Y-%m-%dT%H:%M') if task.endline_date else datetime.now().strftime('%Y-%m-%dT%H:%M')

#         context = {
#         'update_datetime': update_datetime,
#         'current_datetime': datetime.now().strftime('%Y-%m-%dT%H:%M'),
#         'form': form
#     }
#     return render(request, 'add_task.html', context)

# @login_required
# def delete(request, task_id):
#     task = get_object_or_404(Task, id=task_id)
#     task.delete()
#     return redirect('viewall')

# # def submit_task(request):
#     # For now, just redirect to 'viewall' page or any other page you want
#     # return redirect('viewall')
#     # pass