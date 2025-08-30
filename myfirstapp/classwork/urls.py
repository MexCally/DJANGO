from django.urls import path
from classwork.views import HomepageView, AboutView, ContactView, ProfileView, SectionView, FooterView, ExtendView

urlpatterns = [
    path('', HomepageView.as_view(), 
         name = 'home'),

    path('about', AboutView.as_view(), 
         name = 'about'),

    path('contact', ContactView.as_view(), 
         name = 'contact'),   

    path('profile', ProfileView.as_view(), 
         name = 'profile'), 

     path('section', SectionView.as_view(), 
         name = 'section'), 

     path('footer', FooterView.as_view(), 
         name = 'footer'),      

     path('extend', ExtendView.as_view(), 
         name = 'extend'),                    
]