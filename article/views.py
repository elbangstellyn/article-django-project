from django.shortcuts import render
from . models import Article
from django.views.generic import ListView,DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

# Create your views here.


def post(request):
    art = Article.objects.all()
    return render (request , 'post.html', {'art': art})

class Postdetail(DetailView):
    model = Article
    template_name = 'detail.html'

class Createpage (CreateView):
    template_name = 'create.html'
    model = Article
    fields = '__all__'

class Updatepage (UpdateView):
    template_name = 'update.html'
    model= Article
    fields=['title','body']

class Deletepage(DeleteView):
    template_name='delete.html'
    model= Article
    context_object_name='p'
    success_url= reverse_lazy('post')

