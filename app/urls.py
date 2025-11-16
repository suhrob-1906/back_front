from django.urls import path
from django.views.generic import TemplateView
from .views import LessonListCreateView

urlpatterns = [
    path("api/lessons/", LessonListCreateView.as_view(), name="lessons_api"),
    path("", TemplateView.as_view(template_name="add.html")),
    path("schedule/", TemplateView.as_view(template_name="schedule.html")),
]
