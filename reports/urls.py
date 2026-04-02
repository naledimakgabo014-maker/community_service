from django.urls import path
from . import views

urlpatterns = [
    path('', views.report_issue, name='home'),
    path('report/', views.report_issue, name='report_issue'),
    path('my_reports/', views.my_reports, name='my_reports'),
]