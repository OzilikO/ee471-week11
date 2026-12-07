from django.contrib import admin

from .models import Choice, Question


# Inline: lets us edit a Question's Choices ON THE SAME PAGE as the Question
# (instead of registering Choice separately and adding them one by one).
# TabularInline = compact table layout (StackedInline would use more space).
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3  # show 3 empty choice rows when adding a question


# ModelAdmin: customizes how Question looks and behaves in the admin.
class QuestionAdmin(admin.ModelAdmin):
    # fieldsets: split the edit form into sections.
    # "collapse" class makes the "Date information" section collapsible.
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]
    # Show the Choice rows (ChoiceInline) inside the Question form.
    inlines = [ChoiceInline]
    # Columns on the "change list" page (the list of all questions).
    # A method like was_published_recently can be used as a column too.
    list_display = ["question_text", "pub_date", "was_published_recently"]
    # Sidebar filter by date ("Today", "Past 7 days", ...).
    list_filter = ["pub_date"]
    # Search box that searches in question_text (SQL LIKE).
    search_fields = ["question_text"]


# Register Question WITH our custom options (instead of the default admin).
admin.site.register(Question, QuestionAdmin)
