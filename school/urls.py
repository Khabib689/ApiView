from django.urls import path
from .views import StudentsListApiView, StudentListCreateApiView, StudentsDetailApiView, StudentsDeleteApiView, StudentsUpdateApiView, StudentsCreateApiView, StudentsMixedApiView

urlpatterns=[
    path('student/', StudentsListApiView.as_view()),
    path('student/create/', StudentListCreateApiView.as_view()),
    path('student/detail/<int:pk>/', StudentsDetailApiView.as_view()),
    path('student/delete/<int:pk>/', StudentsDeleteApiView.as_view()),
    path('student/update/<int:pk>/', StudentsUpdateApiView.as_view()),
    path('student/create/', StudentsCreateApiView.as_view()),
    path('student/mixed/<int:pk>/', StudentsMixedApiView.as_view(), name='student_mixed')]