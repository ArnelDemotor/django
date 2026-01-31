from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Home page
def home(request):
    Students = Student.objects.all()
    return render(request, "home.html", {'Students': Students})

# Add student page
def create_view(request):
    return render(request, "create.html")

# Handle form submission for adding student
def create_student(request):
    if request.method == "POST":
        s_id = request.POST.get("s_id")
        s_name = request.POST.get("s_name")
        s_dept = request.POST.get("s_dept")
        if s_id and s_name and s_dept:
            Student.objects.create(s_id=s_id, s_name=s_name, s_dept=s_dept)
        return redirect("/")
    return render(request, "create.html")

# Delete student (by Django primary key)
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("/")

# Update student page
def update_view(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, "update.html", {"student": student})

# Handle update form submission
def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.s_name = request.POST.get("s_name")
        student.s_dept = request.POST.get("s_dept")
        student.s_id = request.POST.get("s_id")  # Optional: allow updating s_id
        student.save()
        return redirect("/")
    return render(request, "update.html", {"student": student})
