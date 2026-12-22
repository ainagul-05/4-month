from django.shortcuts import render
from django.http import HttpResponse


def book_views(request):
    return HttpResponse("1.Amomic Habits \n 2. The Subtle Art of Not Giving a F*ck \n 3. The 5 AM Club \n 4. The Power of Habit \n 5. The Alchemist")

def writers_views(request):
    return HttpResponse("1. James Clear \n 2. Mark Manson \n 3. Robin Sharma \n 4. Charles Duhigg \n 5. Paulo Coelho")

def about_me_views(request):
    return HttpResponse("My name is Ainagul, I am 21 years old. I am a student of Backend development. I am interested in programming and I want to become a professional programmer in the future.")