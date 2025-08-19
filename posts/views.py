from django.views.generic.edit import CreateView
from django.views.generic import DetailView
from .models import Post
from .forms import PostCreateForm
from .forms import CommentCreateForm
from django.contrib import messages
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.http import JsonResponse

# Create your views here.
@method_decorator(login_required, name='dispatch')
class PostCreateView(CreateView):
    template_name = 'posts/post_create.html'
    model = Post
    form_class = PostCreateForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.add_message(self.request, messages.SUCCESS, "Publicación creada correctamente.")
        return super(PostCreateView, self).form_valid(form)
    
@method_decorator(login_required, name='dispatch')
class PostDetailView(DetailView, CreateView):
    template_name = 'posts/post_detail.html'
    model = Post
    context_object_name = 'post'
    form_class = CommentCreateForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.post = self.get_object()
        return super(PostDetailView, self).form_valid(form)
    
    def get_success_url(self):
        messages.add_message(self.request, messages.SUCCESS, "Comentario añadido correctamente.")
        return reverse_lazy('post_detail', args= [self.get_object().pk])

@login_required
def like_post(request, pk):
    post = Post.objects.get(pk=pk)
    if request.user in post.likes.all():
        messages.add_message(request, messages.INFO, "Ya no te gusta esta publicación.")
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
        messages.add_message(request, messages.INFO, "Te gusta esta publicación.")

    return HttpResponseRedirect(reverse_lazy('post_detail', args=[pk]))

@login_required
def like_post_ajax(request, pk):
    post = Post.objects.get(pk=pk)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
        return JsonResponse({
            'liked': False, 
            'message': 'Ya no te gusta esta publicación.',
            'nlikes': post.likes.count()
            })
    else:
        post.likes.add(request.user)
        return JsonResponse({
            'liked': True, 
            'message': 'Te gusta esta publicación.',
            'nlikes': post.likes.count()
            })

