from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('list/', views.document_list, name='document_list'),
    path('upload/', views.upload_document, name='upload_document'),

    # ✅ THIS MUST EXIST
    path('forward/<int:doc_id>/', views.forward_document, name='forward_document'),

    path('approve/<int:doc_id>/', views.approve_document, name='approve_document'),
    path('reject/<int:doc_id>/', views.reject_document, name='reject_document'),
]