from django.urls import path 

from .views import home, user_list, create_user

urlpatterns = [
    path('home/', home),
    path('user-list', user_list, name = 'user_list'),
    path('create-user', create_user, name = 'create_user')

]

