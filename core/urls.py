"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from tasks.views import TarefaListView, TarefaDetailView, criar_tarefa, editar_tarefa, excluir_tarefa


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TarefaListView.as_view(), name='tarefa_list'),
    path('<int:pk>/', TarefaDetailView.as_view(), name='tarefa_detail'),
    path('nova/', criar_tarefa, name='criar_tarefa'),
    path('editar/<int:pk>/', editar_tarefa, name='editar_tarefa'),
    path('excluir/<int:pk>/', excluir_tarefa, name='excluir_tarefa'),
]
