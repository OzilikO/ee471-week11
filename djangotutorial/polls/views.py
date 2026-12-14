from django.db.models import F
from django.http import HttpResponseRedirect, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils import timezone
from django.views import generic

from .models import Choice, Question


def hello(request):
    """GET /api/hello/?name=<name> -> {"message": "Hello, <name>!"}.

    Returns a 400 JSON error when the ``name`` query parameter is missing.
    """
    name = request.GET.get("name")
    if not name:
        return JsonResponse({"error": "name query parameter is required"}, status=400)
    return JsonResponse({"message": f"Hello, {name}!"})


# Generic views: Django already knows how to "show a list of objects" and
# "show one object", so we only tell it which model/template to use instead
# of writing the query + render() code by hand like in Part 3.


# ListView -> renders a list of objects.
class IndexView(generic.ListView):
    template_name = "polls/index.html"
    # The template loops over "latest_question_list", so we rename the
    # default context variable (which would be "question_list").
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """
        Return the last five published questions (not including those set to be
        published in the future).
        """
        # pub_date__lte = "pub_date <= now" -> hides future questions (Part 5).
        # "-pub_date" = newest first; [:5] = SQL LIMIT 5.
        return Question.objects.filter(pub_date__lte=timezone.now()).order_by(
            "-pub_date"
        )[:5]


# DetailView -> fetches ONE Question using the <pk> from the URL
# (returns 404 automatically if it doesn't exist) and passes it to the
# template as "question".
class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"

    def get_queryset(self):
        """
        Excludes any questions that aren't published yet.
        """
        # Without this, someone could open /polls/<id>/ of a future question
        # by guessing its id. Now it returns 404 instead (Part 5).
        return Question.objects.filter(pub_date__lte=timezone.now())


# Same as DetailView, but renders the results page (vote counts).
class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"


# Handles the POST request sent by the voting form in detail.html.
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        # request.POST["choice"] is the id of the radio button the user picked.
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # KeyError = no choice was selected; DoesNotExist = invalid id.
        # Redisplay the question voting form with an error message.
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        # F("votes") + 1 makes the DATABASE do the increment
        # (UPDATE ... SET votes = votes + 1), which avoids a race condition
        # when two users vote at the same time.
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        # reverse() builds the URL from its name: "/polls/<id>/results/".
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))
