from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class HomepageView(TemplateView):
    template_name = 'personalapp/index.html'

class AboutView(TemplateView):
    template_name = 'personalapp/about.html'

class ContactView(TemplateView):
    template_name = 'personalapp/contact.html'

class ProgramsView(TemplateView):
    template_name = 'personalapp/programs.html'

class BaseView(TemplateView):
    template_name="personalapp/base.html"
     