from django.urls import path

from . import views

# Namespace: lets templates use {% url 'polls:detail' ... %} so URL names
# don't clash with other apps.
app_name = "polls"
urlpatterns = [
    # /polls/
    path("", views.IndexView.as_view(), name="index"),
    # /polls/5/  -> generic DetailView expects the id to be called "pk"
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    # /polls/5/results/
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    # /polls/5/vote/  -> function view, so it keeps "question_id"
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
