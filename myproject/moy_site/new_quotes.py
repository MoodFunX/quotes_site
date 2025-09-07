from django import forms
from .models import Quote
from django.core.exceptions import ValidationError

class QuoteForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ['text', 'source', 'weight']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'cols': 50}),
            'source': forms.TextInput(attrs={'size': 50}),
            'weight': forms.NumberInput(attrs={'min': 1}),
        }

    def clean_text(self):
        text = self.cleaned_data['text']
        if Quote.objects.filter(text=text).exists():
            raise ValidationError("Цитата уже существует!")
        return text

    def clean_source(self):
        source = self.cleaned_data['source']
        count = Quote.objects.filter(source=source).count()
        if count >= 3:
            raise ValidationError("У этого источника уже есть 3 цитаты!")
        return source