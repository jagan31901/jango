from django.shortcuts import render

def home(request):
    context={"page_title":"home","welcome_message":"welcome to our class site ."}
    return render(request,"pages/home.html",context)

def about(request):
    context={"page_title":"about","course_name":"django foundation"}
    return render(request,"pages/about.html",context)