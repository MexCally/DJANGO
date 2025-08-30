from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class HomepageView(TemplateView):
    template_name = 'classwork/home.html'

class AboutView(TemplateView):
    template_name = 'classwork/about.html'

class ContactView(TemplateView):
    template_name = 'classwork/contact.html'

class ProfileView(TemplateView):
    template_name = 'classwork/profile.html'

class SectionView(TemplateView):
    template_name = 'classwork/section.html'   

class FooterView(TemplateView):
    template_name = 'classwork/footer.html'        

class ExtendView(TemplateView):
    template_name="classwork/extend.html"
     