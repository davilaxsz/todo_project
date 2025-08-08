from django.db import models

class Tarefa(models.Model):
    title = models.CharField("Título", max_length=200)
    description = models.TextField("Descrição", blank=True, null=True)
    created_at = models.DateTimeField("Criada em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizada em", auto_now=True)

    def __str__(self):
        return self.title
