from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .forms import LoginForm, PatientForm
from .models import Patient

# Create your views here.


def lofin_view(request):
    form = LoginForm(data=request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("patient_list")

    return render(request, "login.html", {"form": form})


@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(
        request,
        "patients.html",
        {"patients": patients, "username": request.user.username},
    )


@login_required
def add_patient(request):
    form = PatientForm()

    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("patient_list")

    return render(request, "add_patient.html", {"form": form})


@login_required
def update_patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm(instance=patient)

    return render(request, "update_patient.html", {"form": form})


@login_required
def delete_patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == "POST":
        patient.delete()
        return redirect("patient_list")

    return render(request, "delete_patient.html", {"patient": patient})


def logout_view(request):
    logout(request)
    return redirect("login")
