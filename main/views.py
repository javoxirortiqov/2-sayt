from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product, Category, Order, OrderItem


def product_list(request):
    category_id = request.GET.get('category')
    products = Product.objects.all()

    if category_id:
        products = products.filter(category_id=category_id)

    categories = Category.objects.all()

    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'main/product_list.html', context)   # ← shu qatorni tekshiring


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'main/product_detail.html', {'product': product})


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart
    messages.success(request, "Mahsulot savatga qo'shildi!")
    return redirect('product_list')


def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'main/cart.html', context)


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart
        messages.success(request, "Mahsulot savatdan o'chirildi!")

    return redirect('cart_view')


def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        messages.warning(request, "Savatingiz bo'sh!")
        return redirect('product_list')

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        order = Order.objects.create(
            full_name=full_name,
            phone=phone,
            address=address,
        )

        for product_id, quantity in cart.items():
            product = get_object_or_404(Product, id=product_id)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
            )

        request.session['cart'] = {}
        messages.success(request, "Buyurtmangiz qabul qilindi!")
        return redirect('order_success')

    return render(request, 'main/checkout.html')


def order_success(request):
    return render(request, 'main/order_success.html')