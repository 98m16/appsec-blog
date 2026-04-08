from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Article


class ArticleListView(ListView):
    model = Article
    template_name = 'appsec_blog/article_list.html'
    context_object_name = 'articles'
    paginate_by = 10


class ArticleDetailView(DetailView):
    model = Article
    template_name = 'appsec_blog/article_detail.html'
    context_object_name = 'article'


class ArticleCreateView(LoginRequiredMixin, CreateView):
    model = Article
    template_name = 'appsec_blog/article_form.html'
    fields = ['titre', 'contenu', 'auteur', 'image']
    success_url = reverse_lazy('article_list')


class ArticleUpdateView(LoginRequiredMixin, UpdateView):
    model = Article
    template_name = 'appsec_blog/article_form.html'
    fields = ['titre', 'contenu', 'auteur', 'image']
    
    def get_success_url(self):
        return reverse_lazy('article_detail', kwargs={'pk': self.object.pk})


class ArticleDeleteView(LoginRequiredMixin, DeleteView):
    model = Article
    template_name = 'appsec_blog/article_confirm_delete.html'
    success_url = reverse_lazy('article_list')
