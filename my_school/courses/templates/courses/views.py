def index(request):
    courses = Course.objects.all()
    return render(request, 'courses/index.html', {'courses': courses})
