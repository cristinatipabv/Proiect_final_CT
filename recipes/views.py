from django.shortcuts import render, redirect
from django.http import HttpResponse

from recipes.forms import RecipeForm
from recipes.models import Recipe
from django.http.request import HttpRequest
# Create your views here.


def recipe_list(request: HttpRequest):
    recipes = Recipe.objects.all()
    context = {'recipes': recipes}
    return render(request, 'recipes/home.html', context)

def create_recipe(request: HttpRequest):
    if request.method == 'POST':
        form = RecipeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("recipe_list")
    else:
        form = RecipeForm()

    context = {'form': form}
    return render(request, 'recipes/recipe_form.html', context)


def hello_w(request: HttpRequest):
    return render(request, 'recipes/home.html')

def simple_endpoint(request: HttpRequest):
    return HttpResponse("{'content': 'Hello my resp'}", status=200)

