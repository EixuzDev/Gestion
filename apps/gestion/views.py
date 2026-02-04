from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import UserSerializer
from .models import Usuario

# Create your views here.
@api_view(['GET','POST'])
def user(self,request):
    if request.method == 'GET':
        user = Usuario.objects.all()
        serializer = UserSerializer(user, many=True)
        Response(serializer.data, status=status.HTTP_200_OK)

    if request.method=='POST':
        serializer = UserSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            Response({'Mensaje':'Creado'}, status=status.HTTP_201_CREATED)
        Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT','DELETE'])
def user_edit(request, pk):
    if request.method =='PUT':
        serializer = UserSerializer(pk=pk, data = request.data)
        if serializer.is_valid():
            serializer.save()
            Response({'Modificado'}, status=status.HTTP_200_OK)
    
    if request.method=='DELETE':
        user = Usuario.delete()
        Response({'Eliminado'}, status=status.HTTP_204_NO_CONTENT)