from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Tarefa

class TarefaListView(ListView):
    model = Tarefa
    template_name = 'templates/tarefa_list.html'
    context_object_name = 'tasks'

class TarefaDetailView(DetailView):
    model = Tarefa
    template_name = 'templates/tarefa_detail.html'
