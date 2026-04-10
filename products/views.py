from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer

    def get_queryset(self):
        # BUG (Issue 2): soft-delete filter is not applied, so "deleted" products
        # reappear in the list after the page is refreshed.
        return Product.objects.all().order_by('id')

    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        last = Product.objects.order_by('-sku').first()
        data['sku'] = (last.sku + 1) if last else 1
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def destroy(self, request, *args, **kwargs):
        product = self.get_object()
        # BUG (Issue 2): this does NOT actually persist the deletion.
        product.is_deleted = True
        # missing: product.save()
        return Response(status=status.HTTP_200_OK)
