from django import forms

from apps.chat.models import Message


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ('body',)