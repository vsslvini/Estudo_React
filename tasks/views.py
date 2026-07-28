from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TaskForm
from .models import Task


def cadastro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('lista_tarefas')
    else:
        form = UserCreationForm()
    return render(request, 'tasks/cadastro.html', {'form': form})


@login_required
def lista_tarefas(request):
    tarefas = Task.objects.filter(owner=request.user)
    return render(request, 'tasks/lista.html', {'tarefas': tarefas})


@login_required
def criar_tarefa(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            tarefa = form.save(commit=False)
            tarefa.owner = request.user
            tarefa.save()
            return redirect('lista_tarefas')
    else:
        form = TaskForm()
    return render(request, 'tasks/form.html', {'form': form, 'titulo_pagina': 'Nova tarefa'})


@login_required
def editar_tarefa(request, pk):
    tarefa = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            return redirect('lista_tarefas')
    else:
        form = TaskForm(instance=tarefa)
    return render(request, 'tasks/form.html', {'form': form, 'titulo_pagina': 'Editar tarefa'})


@login_required
def deletar_tarefa(request, pk):
    tarefa = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == 'POST':
        tarefa.delete()
    return redirect('lista_tarefas')


# PADRÃO HÍBRIDO PROPOSITAL — vira exercício de refatoração pra API depois
@login_required
def toggle_concluida(request, pk):
    try:
        tarefa = Task.objects.get(pk=pk, owner=request.user)
        tarefa.concluida = not tarefa.concluida
        tarefa.save()
        return JsonResponse({'id': tarefa.id, 'concluida': tarefa.concluida})
    except Task.DoesNotExist:
        return HttpResponse('<b>Erro ao atualizar</b>', status=400)
