# permissions/urls.py

from django.urls import path

from permissions.views import DashBoardView

urlpatterns = [
    # You can add test views here later
    path('dashboard/', DashBoardView.as_view(), name='dashboard-get'),
]
