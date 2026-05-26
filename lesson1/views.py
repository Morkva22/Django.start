from django.shortcuts import render

def home_page(request):
    return render(request, 'main/home.html')


def about_page(request):
    return render(request, 'main/about.html')


def contacts_page(request):
    return render(request, 'main/contacts.html')


def lerning_page(request):
    return render(request, 'main/lerning.html')


def tarifs_page(request):
    return render(request, 'main/tarifs.html')


def info_page(request):
    return render(request, 'main/info.html')


def location_page(request):
    return render(request, 'main/location.html')


def news_page(request):
    return render(request, 'main/news.html')


def licence_page(request):
    return render(request, 'main/licence.html')


def forums_page(request):
    return render(request, 'main/forums.html')
