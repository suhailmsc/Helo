from django import forms
from django.shortcuts import get_object_or_404, redirect, render

from .models import Profile


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['name', 'age', 'ambition', 'city', 'hobby', 'photo']
        widgets = {'photo': forms.FileInput(attrs={'accept': 'image/*'})}


def create(request):
    form = ProfileForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        return redirect('detail', pk=form.save().pk)
    return render(request, 'form.html', {'form': form})


def detail(request, pk):
    return render(request, 'detail.html', {'p': get_object_or_404(Profile, pk=pk)})
