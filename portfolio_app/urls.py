from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('students/', views.StudentListView.as_view(), name='student-list'),
    path('students/add/', views.StudentCreateView.as_view(), name='student-create'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    path('students/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='student-update'),

    path('portfolios/add/', views.PortfolioCreateView.as_view(), name='portfolio-create'),
    path('portfolios/<int:pk>/', views.PortfolioDetailView.as_view(), name='portfolio-detail'),
    path('portfolios/<int:pk>/edit/', views.PortfolioUpdateView.as_view(), name='portfolio-update'),
]