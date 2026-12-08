
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

def student_list(request):
    students = Student.objects.all().order_by('-id')
    return render(request, 'core/list.html', {'students': students})

def dashboard(request):
    total_students = Student.objects.count()
    total_courses = Student.objects.values('course').distinct().count()

    return render(request, 'core/dashboard.html', {
        'total_students': total_students,
        'total_courses': total_courses
    })

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'core/form.html', {'form': form})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'core/detail.html', {'student': student})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'core/detail.html', {'student': student})
