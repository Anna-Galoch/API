from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from main.models import Product, Review
from main.serializers import ProductListSerializer, ProductDetailsSerializer, ReviewSerializer

@api_view(['GET'])
def products_list_view(request):
    products = Product.objects.all()
    serializer = ProductListSerializer(products, many=True)
    return Response(serializer.data)

class ProductDetailsView(APIView):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        serializer = ProductDetailsSerializer(product)
        return Response(serializer.data)

class ProductFilteredReviews(APIView):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        reviews = product.comments.all()
        
        mark = request.query_params.get('mark')
        if mark:
            reviews = reviews.filter(mark=mark)
            
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)