
from django.shortcuts import render, redirect, get_object_or_404
from .models import Teacher


# Display all teachers
def teachers_list(request):
    teachers = Teacher.objects.all()

    return render(
        request,
        "index.html",
        {"allteachers": teachers}
    )


# Add a new teacher
def add_teachers(request):

    if request.method == "POST":

        name = request.POST.get("name")
        subject = request.POST.get("subject")
        email = request.POST.get("email")
        contact = request.POST.get("contact")
        image = request.FILES.get("image")

        teacher = Teacher(
            name=name,
            subject=subject,
            email=email,
            contact=contact,
            image=image
        )

        teacher.save()

        return redirect("all-teachers")

    return redirect("all-teachers")


# Update existing teacher
def update_teacher(request, id):

    teacher = get_object_or_404(Teacher, id=id)

    if request.method == "POST":

        teacher.name = request.POST.get("name")
        teacher.subject = request.POST.get("subject")
        teacher.email = request.POST.get("email")
        teacher.contact = request.POST.get("contact")

        image = request.FILES.get("image")

        # Update image only if a new image is uploaded
        if image:
            teacher.image = image

        teacher.save()

        return redirect("all-teachers")

    return redirect("all-teachers")


# Delete teacher
def delete_teacher(request, id):

    teacher = get_object_or_404(Teacher, id=id)

    if request.method == "POST":
        teacher.delete()

    return redirect("all-teachers")

        

    
