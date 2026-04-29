import os
from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
from store.models import Product, ReviewRating


def home(request):
    products = Product.objects.filter(is_available=True).order_by('created_date')

    reviews = None
    for product in products:
        reviews = ReviewRating.objects.filter(product_id=product.id, status=True)

    return render(request, 'home.html', {
        'products': products,
        'reviews': reviews,
    })


# ✅ THIS MUST EXIST
def tryon_page(request):
    dress = request.GET.get('dress', '')
    return render(request, 'tryon.html', {'dress': dress})


# ✅ MAIN LOGIC
def tryon_view(request):
    if request.method == "POST":
        image = request.FILES.get('image')
        dress = request.POST.get('dress')

        if not image or not dress:
            return JsonResponse({"error": "Missing data"})

        # Fix double dress issue
        if dress.startswith("dressdress"):
            dress = dress.replace("dressdress", "dress")

        # ✅ Detect person from filename
        filename = image.name.lower()

        if "person1" in filename:
            person_name = "person1"
        elif "person2" in filename:
            person_name = "person2"
        else:
            return JsonResponse({
                "error": "Please upload person1 or person2 image"
            })

        # ✅ Correct filename
        output_filename = f"{person_name}_{dress}.jpg"
        output_path = os.path.join(settings.MEDIA_ROOT, "outputs", output_filename)

        print("Looking for:", output_filename)

        if os.path.exists(output_path):
            return JsonResponse({
                "output_image": settings.MEDIA_URL + "outputs/" + output_filename
            })
        else:
            return JsonResponse({
                "error": f"Output not found: {output_filename}"
            })

    return JsonResponse({"error": "Invalid request"})
def color_analysis(request):
    return render(request, 'color_analysis.html')
