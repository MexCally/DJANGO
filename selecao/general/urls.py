from django.urls import path 
from general.views import HomepageView, BlogView,BlogdetailsView, PortfolioView,ServiceView, TeamView, AboutView, ContactView
urlpatterns = [
    path('', HomepageView.as_view(),name = 'home'),
    path('blog', BlogView.as_view(),name = 'blog'),
    path('blogdetails', BlogdetailsView.as_view(),name = 'blogdetails'),
    path('portfolio', PortfolioView.as_view(),name = 'portfolio'),
    path('service', ServiceView.as_view(),name = 'service'),
    path('team', TeamView.as_view(),name = 'team'),
    path('about', AboutView.as_view(),name = 'about'),
    path('contact', ContactView.as_view(),name = 'contact'),
   
]


