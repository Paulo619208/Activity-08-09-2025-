from django import forms
from .models import Tweet

BAD_WORDS = ["shit", "fuck", "bobo"]

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['content', 'image']

    def clean_content(self):
        content = self.cleaned_data.get("content", "")
        for bad_word in BAD_WORDS:
            if bad_word.lower() in content.lower():
                raise forms.ValidationError(f"Your tweet contains prohibited word: {bad_word}")
        return content