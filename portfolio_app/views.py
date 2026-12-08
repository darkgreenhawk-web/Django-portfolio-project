from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, UpdateView

from .models import Student, Portfolio


def index(request):
    active_portfolios = Portfolio.objects.filter(is_active=True)
    return render(request, 'portfolio_app/index.html', {'active_portfolios': active_portfolios})


# ---------- Student views ----------

class StudentListView(ListView):
    model = Student
    template_name = 'portfolio_app/student_list.html'
    context_object_name = 'students'


class StudentDetailView(DetailView):
    model = Student
    template_name = 'portfolio_app/student_detail.html'
    context_object_name = 'student'


class StudentCreateView(CreateView):
    model = Student
    fields = ['name', 'email', 'major']
    template_name = 'portfolio_app/student_form.html'
    success_url = reverse_lazy('student-list')


class StudentUpdateView(UpdateView):
    model = Student
    fields = ['name', 'email', 'major']
    template_name = 'portfolio_app/student_form.html'

    def get_success_url(self):
        return reverse_lazy('student-detail', kwargs={'pk': self.object.pk})


# ---------- Portfolio views ----------

class PortfolioDetailView(DetailView):
    model = Portfolio
    template_name = 'portfolio_app/portfolio_detail.html'
    context_object_name = 'portfolio'


class PortfolioCreateView(CreateView):
    model = Portfolio
    fields = ['student', 'title', 'contact_email', 'about', 'is_active']
    template_name = 'portfolio_app/portfolio_form.html'

    def get_initial(self):
        # Pre-select the student when coming from a student's page (?student=<pk>)
        initial = super().get_initial()
        student_pk = self.request.GET.get('student')
        if student_pk:
            initial['student'] = student_pk
        return initial

    def get_success_url(self):
        return reverse_lazy('portfolio-detail', kwargs={'pk': self.object.pk})


class PortfolioUpdateView(UpdateView):
    model = Portfolio
    fields = ['title', 'contact_email', 'about', 'is_active']
    template_name = 'portfolio_app/portfolio_form.html'

    def get_success_url(self):
        return reverse_lazy('portfolio-detail', kwargs={'pk': self.object.pk})