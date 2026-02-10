from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView
from django.views.generic.edit import UpdateView, DeleteView, CreateView
from django.contrib.messages.views import SuccessMessageMixin
from .models import Task
from .forms import TodoForm

# Function-Based Views
def add(request):
    task1 = Task.objects.all()  # Fixed typo: object → objects
    if request.method == 'POST':
        name = request.POST.get('task', '')
        priority = request.POST.get('priority', '')
        date = request.POST.get('date', '')
        task = Task(name=name, priority=priority, date=date)
        task.save()
    return render(request, 'home.html', {'task1': task1})


def delete(request, taskid):
    task = Task.objects.get(id=taskid)
    if request.method == 'POST':
        task.delete()
        return redirect('/')
    return render(request, 'delete.html')


def update(request, id):
    task = Task.objects.get(id=id)
    f = TodoForm(request.POST or None, instance=task)
    if f.is_valid():
        f.save()
        return redirect('/')
    return render(request, 'edit.html', {'f': f, 'task': task})

# Class-Based Views
class TaskListView(ListView):  # Capitalized class name
    model = Task
    template_name = 'home.html'
    context_object_name = 'task1'


class TaskDetailView(DetailView):
    model = Task
    template_name = 'detail.html'
    context_object_name = 'task'


class TaskDeleteView(DeleteView):  # Capitalized class name
    model = Task
    template_name = 'delete.html'
    success_url = reverse_lazy('cbvhome')


class TaskUpdateView(UpdateView):  # Capitalized class name
    model = Task
    template_name = 'update.html'  # Fixed typo: updade.html → update.html
    context_object_name = 'task'
    fields = ('name', 'priority', 'date')

    def get_success_url(self):
        return reverse_lazy('cbvdetail', kwargs={'pk': self.object.id})  # Fixed typo: reserve_lazy → reverse_lazy


class TaskCreateView(SuccessMessageMixin, CreateView):  # Capitalized class name
    model = Task
    form_class = TodoForm  # Fixed typo: from_class → form_class
    template_name = 'create.html'
    success_url = reverse_lazy('cbvhome')
    success_message = 'Task created successfully.'
