import datetime

from django.contrib import admin
from django.db import models
from django.utils import timezone


# A model = one database table. Each class attribute = one column.
# Django creates the table from this class via makemigrations + migrate.


class Question(models.Model):
    # CharField -> VARCHAR(200) column for the question text.
    question_text = models.CharField(max_length=200)
    # DateTimeField -> datetime column; "date published" is the
    # human-readable name shown in the admin.
    pub_date = models.DateTimeField("date published")

    # __str__ controls how an object is displayed (shell, admin)
    # e.g. <Question: What's up?> instead of <Question: Question object (1)>.
    def __str__(self):
        return self.question_text

    # Custom method: True if the question was published in the last 24 hours.
    # Part 5 bug fix: the old version only checked ">= 1 day ago", so a
    # question dated in the FUTURE also returned True. Now pub_date must be
    # between (now - 1 day) and now.
    # @admin.display (Part 7) controls how this method looks as an admin column:
    #   boolean=True  -> shows a green check / red X icon instead of True/False
    #   ordering      -> column becomes sortable, using the pub_date field
    #   description   -> column header text
    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?",
    )
    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now


class Choice(models.Model):
    # ForeignKey -> each Choice belongs to ONE Question (many-to-one).
    # on_delete=CASCADE: deleting a Question also deletes its Choices.
    # It also gives Question a reverse lookup: question.choice_set.all()
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    # Vote counter, starts at 0.
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text
