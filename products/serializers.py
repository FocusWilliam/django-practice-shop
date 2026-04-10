from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'sku', 'name', 'price', 'description', 'tags', 'stock', 'created_at']
        read_only_fields = ['id', 'sku', 'created_at']

    def validate_tags(self, value):
        # BUG (Issue 1): validation is silently bypassed when tags is missing or empty.
        # The admin panel sends requests without tags and they succeed anyway.
        if value and len(value) < 3:
            raise serializers.ValidationError("At least 3 tags are required")
        return value
