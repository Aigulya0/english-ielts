from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Student, IELTSProgress
from .forms import IELTSProgressForm


# Главная страница — показывает все курсы
def index(request):
    courses = Course.objects.all()
    return render(request, 'courses/index.html', {'courses': courses})


# Список всех курсов
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})


# Подробная страница курса (название, описание, студенты)
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    students = course.students.all()
    return render(request, 'courses/course_detail.html', {
        'course': course,
        'students': students
    })


# Просмотр IELTS прогресса
def ielts_progress(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    progress_list = IELTSProgress.objects.filter(course=course)
    return render(request, 'courses/ielts_progress.html', {
        'course': course,
        'progress_list': progress_list
    })


# Добавление прогресса
def add_progress(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        form = IELTSProgressForm(request.POST)
        if form.is_valid():
            progress = form.save(commit=False)
            progress.course = course
            progress.save()
            return redirect('ielts_progress', course_id=course.id)
    else:
        form = IELTSProgressForm()

    return render(request, 'courses/add_progress.html', {
        'form': form,
        'course': course
    })

