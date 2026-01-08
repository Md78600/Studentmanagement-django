from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm


# ➕ CREATE STUDENT
def create_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)  # FILES for photo
        if form.is_valid():
            form.save()
            return redirect('read_students')
    else:
        form = StudentForm()

    return render(request, 'create.html', {
        'form': form
    })


# 📄 READ + 🔍 SEARCH STUDENTS
def read_students(request):
    query = request.GET.get('q', '').strip()

    if query:
        students = Student.objects.filter(
            first_name__icontains=query
        )
    else:
        students = Student.objects.all()

    return render(request, 'read.html', {
        'students': students,
        'query': query
    })


# ✏️ UPDATE STUDENT
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(
            request.POST,
            request.FILES,      # FILES for photo update
            instance=student
        )
        if form.is_valid():
            form.save()
            return redirect('read_students')
    else:
        form = StudentForm(instance=student)

    return render(request, 'update.html', {
        'form': form,
        'student': student
    })


# 🗑 DELETE STUDENT
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('read_students')
