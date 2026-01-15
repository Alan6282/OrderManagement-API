from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .permissions import IsCustomerOrAdmin
from .models import Order 
from .serializers import OrderSerializer,OrderCreateSerializer,OrderItemCreateSerializer,OrderItemSerializer
from rest_framework.response import Response
from rest_framework import  status

class OrderViewSet(ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsCustomerOrAdmin]


    def get_queryset(self):
        """
        - customers see only their orders 
        - Admins see all orders

        """
        user = self.request.user
        if user.is_staff or user.is_superuser:
            return Order.objects.all().prefetch_related('items__product')
        return Order.objects.filter(user=user).prefetch_related('items__product')
    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer
    
    def create(self, request, *args, **kwargs):
        """Create a new order with nested items"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        try:
            order = serializer.save()
            output_serializer = OrderSerializer(order)
            return Response(output_serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        

     
    def update(self, request, *args, **kwargs):
        """Only admins can update orders (e.g., change status)"""
        if not (request.user.is_staff or request.user.is_superuser):
            return Response(
                {'error': 'Only admins can update orders'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Only allow updating status
        allowed_fields = {'status'}
        if not set(request.data.keys()).issubset(allowed_fields):
            return Response(
                {'error': 'Only status can be updated'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Prevent deletion, only allow cancellation"""
        return Response(
            {'error': 'Orders cannot be deleted. Use status update to cancel.'},
            status=status.HTTP_405_METHOD_NOT_ALLOWED
        )

    