from django.urls import path
from .views import LoginView, ActivityLogs,ItemListView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("logs/", ActivityLogs.as_view(), name="activity-logs"),
    path("items/", ItemListView.as_view(), name="item-list"),
]