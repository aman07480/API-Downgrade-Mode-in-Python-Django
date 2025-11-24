from rest_framework.views import APIView
from rest_framework.response import Response
from django.core.cache import cache
from .models import Product

class SafeProductList(APIView):
    CACHE_KEY = "product_list_cache"

    def get(self, request):

        # If DB is DOWN → serve stale cache
        if not request.db_alive:
            data = cache.get(self.CACHE_KEY)
            return Response({
                "mode": "DOWNGRADE",
                "data": data or [],
                "message": "DB unavailable — serving stale cached data."
            })

        # Normal mode → Query DB
        products = list(Product.objects.values())
        cache.set(self.CACHE_KEY, products, timeout=3600)
        return Response({
            "mode": "NORMAL",
            "data": products
        })
