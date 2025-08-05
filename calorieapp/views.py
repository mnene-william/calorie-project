from django.shortcuts import render, redirect, get_object_or_404
from .models import FoodItem
from django.utils import timezone
from django.contrib import messages

# Create your views here.

def home(request):

    today = timezone.now().date()

    food_items = FoodItem.objects.filter(entry_date__date= today).order_by('-entry_date')

    total_calories = sum(item.calories for item in food_items)

    context = {'food_items': food_items, 'total_calories': total_calories}

    return render (request, 'home.html', context)

def add_food(request):

    if request.method == 'POST' :
        name = request.POST.get('name')
        calories = request.POST.get('calories')

        if name and calories:
            FoodItem.objects.create(name=name, calories=int(calories))

            messages.success(request, f"You have added {name} successfully!")

            return redirect('home')
    return redirect('home')


def remove_food(request, pk):

    food_item = get_object_or_404(FoodItem, pk=pk)

    food_item.delete()

    messages.info(request, f"{food_item.name} has been deleted successfully!")

    return redirect('home')

def reset_calories(request):

    today = timezone.now().date()
    

    FoodItem.objects.filter(entry_date__date=today).delete()

    messages.info(request, 'You have succesfully reset the daily current count')

    return redirect('home')


