from django.shortcuts import render
from django.views.generic import ListView, DetailView, criar_tarefa, editar_tarefa, excluir_tarefa
from .models import Tarefa

class TarefaListView(ListView):
    model = Tarefa
    template_name = 'templates/tarefa_list.html'
    context_object_name = 'tasks'

class TarefaDetailView(DetailView):
    model = Tarefa
    template_name = 'templates/tarefa_detail.html'

def criar_tarefa(request):
    if request.method == 'POST':
        form = TarefaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tarefas')
    else:
        form = TarefaForm()
    return render(request, 'tarefas/form.html', {'form': form, 'titulo': 'Nova Tarefa'})

def editar_tarefa(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if request.method == 'POST':
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            return redirect('lista_tarefas')
    else:
        form = TarefaForm(instance=tarefa)
    return render(request, 'tarefas/form.html', {'form': form, 'titulo': 'Editar Tarefa'})

def excluir_tarefa(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if request.method == 'POST':
        tarefa.delete()
        return redirect('lista_tarefas')
    return render(request, 'tarefas/confirmar_exclusao.html', {'tarefa': tarefa})