from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Product
from .serializers import ProductSerializer
from .permissions import IsAdminOrReadOnly


class ProductViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]


    def create(self,request,*args,**kwargs):
        try:
            return super().create(request,*args,**kwargs)
        
        except ValidationError as e:
           
           return Response({'error':e.detail},status=status.HTTP_400_BAD_REQUEST)
           
        except Exception as e:
            return Response(
            {'error': 'An unexpected error occurred'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
        

    def update(self, request, *args, **kwargs):
       try:
        return super().update(request, *args, **kwargs)
       except ValidationError as e:
           
           return Response({'error':e.detail},status=status.HTTP_400_BAD_REQUEST)
           
       except Exception as e:
            return Response(
            {'error': 'An unexpected error occurred'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
       

    def destroy(self, request, *args, **kwargs):
       try:
          return super().destroy(request, *args, **kwargs)
       
       
           
       except Exception as e:
            return Response(
            {'error': 'An unexpected error occurred'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
       
    