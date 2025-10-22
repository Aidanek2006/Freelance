from django.urls import path
from .views import *


urlpatterns = [
    path('skill/', SkillAPIView.as_view(), name='skill'),
    path('user/', UserProfileAPIView.as_view(), name='user_profile'),
    path('social_links/', Social_linksAPIView.as_view(), name='social_links'),
    path('category/', CategoryAPIView.as_view(), name='category'),
    path('project/', ProjectAPIView.as_view(), name='project'),
    path('offer/', OfferAPIView.as_view(), name='offer'),
    path('review/', ReviewAPIView.as_view(), name='review'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

]