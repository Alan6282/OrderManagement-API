from rest_framework import serializers
from .models import Order,OrderItem
from apps.products.models import Product

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name',read_only=True)
    subtotal = serializers.DecimalField(max_digits=10,decimal_places=2,read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id','product','product_name','quantity','price','subtotal']
        read_only_fields = ['price']
        
class OrderItemCreateSerializer(serializers.Serializer):
    """Nested serializer for creating order items within an order"""
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)


class OrderSerializer(serializers.ModelSerializer):
    """For OUTPUT - viewing orders"""

    items = OrderItemSerializer(many=True,read_only=True)
    customer_name = serializers.CharField(source='user.username',read_only=True)
    total_amount = serializers.SerializerMethodField()




    class Meta:

        model = Order 
        fields = ['id','user','customer_name','status','items','total_amount','created_at']
        read_only_fields = ['user', 'created_at']

    def get_total_amount(self, obj): 
        """
        Calculate total amount for the order
        obj = the Order instance
        """
        return obj.total_amount 

class OrderCreateSerializer(serializers.Serializer):

    """Serializer for creating orders with nested items"""

    items = OrderItemCreateSerializer(many=True)
    
    def validate_items(self,value):

        if not value:

            raise serializers.ValidationError("Order must contain at least one item.")
        return value 
    
    def create(self,validated_data):
        items_data = validated_data.pop('items')

        order = Order.objects.create(user=self.context['request'].user)

        for item_data in items_data:

            product = Product.objects.get(id=item_data['product_id'])

            #check stock 
            if product.stock < item_data['quantity']:
                order.delete() # Rollback
                raise serializers.ValidationError(
                    f"Insufficient stock for {product.name}. Available: {product.stock}"
                )
            
            # Create order item with current price 
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item_data['quantity'],
                price=product.price 
            )

            # Update stock 

            product.stock -= item_data['quantity']
            product.save()
        
        return order 
    
