from django.shortcuts import render
from .models import CoffeeItem, Dessert, GalleryImage, Contact

def index(request):
    coffees = CoffeeItem.objects.all()
    desserts = Dessert.objects.all()
    gallery = GalleryImage.objects.all()
    contact = Contact.objects.first()
    return render(request, 'cafe/index.html', {
        'coffees': coffees,
        'desserts': desserts,
        'gallery': gallery,
        'contact': contact,
    })