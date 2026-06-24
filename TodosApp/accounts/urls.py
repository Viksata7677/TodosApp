from django.urls import path

from TodosApp.accounts.views import RegisterView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register')
]