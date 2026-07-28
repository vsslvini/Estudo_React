from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.lista_tarefas, name='lista_tarefas'),
    path('tarefas/nova/', views.criar_tarefa, name='criar_tarefa'),
    path('tarefas/<int:pk>/editar/', views.editar_tarefa, name='editar_tarefa'),
    path('tarefas/<int:pk>/deletar/', views.deletar_tarefa, name='deletar_tarefa'),
    path('tarefas/<int:pk>/toggle/', views.toggle_concluida, name='toggle_concluida'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='tasks/login.html'),
        name='login',
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
