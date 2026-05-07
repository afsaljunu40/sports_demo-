from django.shortcuts import render, redirect
from .models import Item, Cart


def items_page(request):
    items = Item.objects.all()
    return render(request, 'items.html', {'items': items})


def add_to_cart(request, item_id):
    cart = request.session.get('cart', {})

    item_id = str(item_id)

    # get quantity from form
    quantity = int(request.POST.get('quantity', 1))

    if item_id in cart:
        cart[item_id] += quantity
    else:
        cart[item_id] = quantity

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('/items/')

def cart_page(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0

    for item_id, quantity in cart.items():
        try:
            item = Item.objects.get(id=int(item_id))

            item_total = item.price * quantity

            cart_items.append({
                'item': item,
                'quantity': quantity,
                'total': item_total
            })

            total_price += item_total

        except Item.DoesNotExist:
            continue  # skip if item deleted

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

def remove_item(request, item_id):
    cart = request.session.get('cart', {})
    item_id = str(item_id)

    if item_id in cart:
        del cart[item_id]

    request.session['cart'] = cart
    return redirect('/cart/')

def clear_cart(request):
    request.session['cart'] = {} 
    request.session.modified = True
    return redirect('/cart/')

def checkout_page(request):
    return render(request, 'checkout.html')