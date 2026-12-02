from django.shortcuts import render
from .forms import RegistrationForms


def index(request):
    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        form = RegistrationForms(request.POST)

        if form.is_valid():
            data = dict(form.cleaned_data)
            data['department_display'] = dict(form.fields['department'].choices).get(data['department'], data['department'])
            data['semester_display'] = dict(form.fields['semester'].choices).get(data['semester'], data['semester'])
            return render(request, 'output.html', {'i': data})
    else:
        form = RegistrationForms()

    return render(request, 'register.html', {'form': form})