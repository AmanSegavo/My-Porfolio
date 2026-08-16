from django.urls import path
from . import views

urlpatterns = [
    path('chat/', views.api_chat, name='api_chat'),
    path('solve-grid/', views.api_solve_grid, name='api_solve_grid'),
    path('rag/status/', views.api_rag_status, name='api_rag_status'),
    path('rag/reindex/', views.api_rag_reindex, name='api_rag_reindex'),
    path('config/set/', views.api_set_config, name='api_set_config'),
]