from rest_framework import permissions

class IsCustomerOrAdmin(permissions.BasePermission):

    """
    - customers can only view/create their own orders
    - Admins can view/update all orders
    
    """

    def has_permission(self, request, view):
        
        # User must be authenticated 

        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):


       # Amins can do anything 

       if request.user.is_staff or request.user.is_superuser:

           return True 


       # customers can only access their own orders 
       # only allow GET requests for customers 
       if request.method in permissions.SAFE_METHODS:
           return obj.user == request.user

       return False 


class IsAdminUser(permissions.BasePermission):

    """Only admin users can perform this action"""

    def has_permission(self, request, view):
        return request.user and (request.user.is_staff or request.user.is_superuser) 