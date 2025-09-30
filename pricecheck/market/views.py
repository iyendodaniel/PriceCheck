from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Product, Unit
from django.db.models import Avg
from django.contrib.auth.decorators import login_required

# Create your views here.

def home_view(request):
    categories = Category.objects.all()  
    trending_products = Product.objects.filter(is_trending=True)[:6]  

    return render(request, "market/index.html", {
        "categories": categories,
        "trending_products": trending_products
    })


# def login_view(request):
#     return render(request, "users/login.html")


# def signup_view(request):
#     return render(request, "users/signup.html")


def categories_view(request):
    categories = Category.objects.all()

    return render(request, 'market/categories.html', {'categories': categories})


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category)
    return render(request, "market/category_detail.html", {"category": category, "products": products})

def search_view(request):
    query = request.GET.get("q", "")
    products = []

    if query:
        products = Product.objects.filter(name__icontains=query)

    return render(request, "market/search_results.html", {
        "query": query,
        "products": products
    })


@login_required
def add_price(request):
    if request.method == "POST":
        category_id = request.POST.get("category")
        name = request.POST.get("product")
        unit_id = request.POST.get("unit")
        quantity = request.POST.get("quantity")
        price = request.POST.get("price")
        location = request.POST.get("location")

        category = Category.objects.get(id=category_id)
        unit = Unit.objects.get(id=unit_id)

        Product.objects.create(
            trader=request.user,
            category=category,
            name=name,
            unit=unit,
            quantity=quantity,
            price=price,
            location=location,
        )

        return redirect("market:home")  # ✅ better to go back to home or detail page

    # if GET, show empty form
    categories = Category.objects.all()
    units = Unit.objects.all()
    return render(request, "market/add_price.html", {"categories": categories, "units": units})


def product_detail(request, pk):
    product = get_object_or_404(Product, id=pk)

    # Fetch all products with the same name + category (from different traders)
    entries = Product.objects.filter(
        name=product.name,
        category=product.category,
        approved=True
    )

    # Calculate average price
    avg_price = entries.aggregate(Avg("price"))["price__avg"]

    return render(request, "market/product_detail.html", {
        "product": product,
        "avg_price": avg_price,
        "entries": entries
    })
