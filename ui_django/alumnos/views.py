import os, requests
from dotenv import load_dotenv
from django.shortcuts import render, redirect
from django.http import HttpResponse, Http404

load_dotenv()
API = os.getenv("API_URL", "http://127.0.0.1:5000")

def lista(request):
    r = requests.get(f"{API}/estudiantes", timeout=5)
    if r.status_code != 200:
        return HttpResponse(r.text, status=r.status_code)
    return render(request, "alumnos/lista.html", {"alumnos": r.json()})

def crear(request):
    if request.method == "POST":
        data = {
            "nombre": request.POST.get("nombre","").strip(),
            "edad": request.POST.get("edad","").strip(),
            "correo": request.POST.get("correo","").strip().lower(),
        }
        r = requests.post(f"{API}/estudiantes", json=data, timeout=5)
        if r.status_code in (200,201):
            return redirect("lista")
        return HttpResponse(r.text, status=r.status_code)
    return render(request, "alumnos/crear.html")

def editar(request, eid:int):
    if request.method == "POST":
        data = {
            "nombre": request.POST.get("nombre","").strip(),
            "edad": request.POST.get("edad","").strip(),
            "correo": request.POST.get("correo","").strip().lower(),
        }
        r = requests.put(f"{API}/estudiantes/{eid}", json=data, timeout=5)
        if r.status_code == 200:
            return redirect("lista")
        return HttpResponse(r.text, status=r.status_code)

    r = requests.get(f"{API}/estudiantes/{eid}", timeout=5)
    if r.status_code == 404:
        raise Http404("Estudiante no encontrado")
    return render(request, "alumnos/editar.html", {"alumno": r.json()})

def borrar(request, eid:int):
    requests.delete(f"{API}/estudiantes/{eid}", timeout=5)
    return redirect("lista")