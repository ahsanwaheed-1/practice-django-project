from django.shortcuts import render
# views.py

def index(request):
    return render(request, "chat/index.html")

def room(request,room_name):
    return render(request, "chat/room.html", {"room_name": room_name})


#____________________________________________________________________
# VIEWS JUST FOR TESTING: -------------------------------------------

from django.http import JsonResponse

def product_detail(request):
    data = {
        'product': {
            'name': 'Test',
            'price': 10,
            'description': 'Test description'
        }
    }
    return JsonResponse(data)