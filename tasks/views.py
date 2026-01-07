from django.db.models import Case, IntegerField, Value, When
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TaskForm
from .models import Task


def task_list(request):
    priority_value = request.GET.get('priority', 'all')
    category_value = request.GET.get('category', 'all')
    sort_value = request.GET.get('sort', 'created')
    today_value = request.GET.get('today', 'all')

    tasks = Task.objects.all()
    if priority_value and priority_value != 'all':
        tasks = tasks.filter(priority=priority_value)
    if category_value and category_value != 'all':
        tasks = tasks.filter(category=category_value)
    if today_value == '1':
        tasks = tasks.filter(is_today=True)

    if sort_value == 'priority':
        tasks = tasks.annotate(
            priority_rank=Case(
                When(priority=Task.Priority.HIGH, then=Value(1)),
                When(priority=Task.Priority.MEDIUM, then=Value(2)),
                When(priority=Task.Priority.LOW, then=Value(3)),
                default=Value(4),
                output_field=IntegerField(),
            )
        ).order_by('priority_rank', '-created_at')
    elif sort_value == 'due_date':
        tasks = tasks.annotate(
            due_null=Case(
                When(due_date__isnull=True, then=Value(1)),
                default=Value(0),
                output_field=IntegerField(),
            )
        ).order_by('due_null', 'due_date', '-created_at')
    elif sort_value == 'category':
        tasks = tasks.order_by('category', '-created_at')
    else:
        tasks = tasks.order_by('-created_at')

    categories = (
        Task.objects.exclude(category='')
        .values_list('category', flat=True)
        .distinct()
        .order_by('category')
    )

    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasks:list')

    context = {
        'tasks': tasks,
        'form': form,
        'categories': categories,
        'selected_priority': priority_value,
        'selected_category': category_value,
        'selected_sort': sort_value,
        'today_only': today_value == '1',
        'sort_choices': [
            ('created', '作成日（新しい順）'),
            ('priority', '重要度'),
            ('due_date', '期日'),
            ('category', 'カテゴリ'),
        ],
        'priority_choices': Task.Priority.choices,
    }

    return render(request, 'tasks/task_list.html', context)


def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.completed = not task.completed
        task.save()
    return redirect('tasks:list')


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
    return redirect('tasks:list')


def toggle_today(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.is_today = not task.is_today
        task.save()
    return redirect('tasks:list')
