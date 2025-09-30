from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.shortcuts import render, redirect
from market.models import Product  # import your Product model

@login_required
def admin_dashboard(request):
    if request.user.role != "admin":
        return redirect("market:home")

    # Fetch products that are not approved yet
    products = Product.objects.filter(approved=False).order_by("-time_stamp")

    return render(request, "admins/admin.html", {
        "products": products
    })


@require_POST
@login_required
def approve_product(request, pk):
    if request.user.role != "admin":
        return redirect("market:home")

    product = Product.objects.get(id=pk)
    product.approved = True
    product.save()
    return redirect("admins:admin_dashboard")

@require_POST
@login_required
def delete_product(request, pk):
    if request.user.role != "admin":
        return redirect("market:home")

    product = Product.objects.get(id=pk)
    product.delete()
    return redirect("admins:admin_dashboard")
