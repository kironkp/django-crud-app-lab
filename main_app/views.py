from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from .forms import WateringForm
from .models import Plant, Watering


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def plant_index(request):
    plants = Plant.objects.all()
    return render(request, 'plants/index.html', {'plants': plants})


def plant_detail(request, plant_id):
    plant = Plant.objects.get(id=plant_id)
    watering_form = WateringForm()
    return render(
        request,
        'plants/detail.html',
        {'plant': plant, 'watering_form': watering_form},
    )


class PlantCreate(LoginRequiredMixin, CreateView):
    model = Plant
    fields = ['name', 'species', 'description', 'age']


class PlantUpdate(LoginRequiredMixin, UpdateView):
    model = Plant
    fields = ['name', 'species', 'description', 'age']


class PlantDelete(LoginRequiredMixin, DeleteView):
    model = Plant
    success_url = reverse_lazy('plant-index')


@login_required
def add_watering(request, plant_id):
    form = WateringForm(request.POST)
    if form.is_valid():
        new_watering = form.save(commit=False)
        new_watering.plant_id = plant_id
        new_watering.save()
    return redirect('plant-detail', plant_id=plant_id)


class WateringUpdate(LoginRequiredMixin, UpdateView):
    model = Watering
    fields = ['date', 'amount', 'notes']

    def get_success_url(self):
        return reverse('plant-detail', kwargs={'plant_id': self.object.plant_id})


class WateringDelete(LoginRequiredMixin, DeleteView):
    model = Watering

    def get_success_url(self):
        return reverse('plant-detail', kwargs={'plant_id': self.object.plant_id})


def signup(request):
    error_message = ''
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('plant-index')
        error_message = 'Invalid sign up - try again'
    form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form, 'error': error_message})
