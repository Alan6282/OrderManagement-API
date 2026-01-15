from rest_framework import status 
from rest_framework.views import APIView
from rest_framework.response import Response 
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.exceptions import ValidationError

from .serializers import *
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken 



class RegisterView(APIView):
    permission_classes = [AllowAny]
    
    def post(self,request):
        try:
            serializer = RegisterSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.save()

            # Generate JWT Tokens
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)


            return Response(

                {

                'id':user.id,
                'username':user.username,
                'refresh': str(refresh),
                'access':access_token,

               },
               
                status=status.HTTP_201_CREATED
            )
        except ValidationError as e:

            return Response(
                {"detail":str(e)},
                status=status.HTTP_400_BAD_REQUEST
                            
            )
        except Exception as e:
            return Response(
            {'error': 'An unexpected error occurred'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
        
class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self,request):
        try:

            serializer = LoginSerializer(
                data = request.data,
                context={'request':request}
            )
            serializer.is_valid(raise_exception=True)
            user = serializer.validated_data['user']

            # Generate JWT Token 
            refresh = RefreshToken.for_user(user)
            access_token=str(refresh.access_token)

           

            return Response(

               {
                'refresh':str(refresh),
                'access':access_token,
              },

                status=status.HTTP_200_OK
            )
        except ValidationError as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
            {'error': 'An unexpected error occurred'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    

    def post(self,request):
        try: 
            serializer = LogoutSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            refresh_token = serializer.validated_data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist() # Blacklist the refresh token 

            return Response(
                {"details":"Logout successful."},
                status=status.HTTP_200_OK   
            )
        except ValidationError as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        except InvalidToken as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        except TokenError as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        except Exception as e:

            return Response(
            {'error': 'An unexpected error occurred'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

class MyTokenRefreshView(TokenRefreshView):

      permission_classes = [AllowAny]  

      def post(self,request,*args,**kwargs): 
          
          try:
              
              #check if refresh tokem is not provided 
              if not request.data.get('refresh'):
                  return Response(
                      {"detail":"Refresh token is required."},
                      status=status.HTTP_400_BAD_REQUEST
                  )
              return super().post(request,*args,**kwargs)
          

          except InvalidToken as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
          except TokenError as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )

          except Exception as e:
         
            
            return Response(
                {"detail": "An error occurred while processing your request."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )