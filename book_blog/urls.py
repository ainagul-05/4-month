from django.urls import path
from book_blog import views

urlpatterns = [
    path('books/', views.book_views),
    path('writers/', views.writers_views),
    path('about_me/', views.about_me_views)
]