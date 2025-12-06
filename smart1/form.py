from django.forms import ModelForm
from .models import QuizResult
class roomform(ModelForm):
    class Meta:
        model = QuizResult
        fields='__all__'