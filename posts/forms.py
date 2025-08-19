from .models import Post
from django import forms
from .models import Comment


class PostCreateForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['image', 'caption']

class CommentCreateForm(forms.ModelForm):
    class Meta:
        model = Comment  
        fields = ['text']
