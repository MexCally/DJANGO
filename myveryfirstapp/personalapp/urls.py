from django.urls import path
from personalapp.views import HomepageView, AboutView, ContactView, ProgramsView, BaseView

urlpatterns = [
    path('', HomepageView.as_view(), 
         name = 'home'),

    path('about', AboutView.as_view(), 
         name = 'about'),

    path('programs', ProgramsView.as_view(), 
         name = 'programs'),     

    path('contact', ContactView.as_view(), 
         name = 'contact'),   

     path('base', BaseView.as_view(), 
         name = 'base'),                    
]