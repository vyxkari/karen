from rest_framework.response import Response
from rest_framework.decorators import  api_view 
from gamelist.models import Games
from .serializers import GameSerializer
from rest_framework import status

@api_view(['GET'])
def  getData(request):
    items = Games.objects.all()
    serializer = GameSerializer(items, many=True)
    return Response(serializer.data)

@api_view(['POST']) 
def addItem(request):
    serializer = GameSerializer(data=request.data)
    if serializer.is_valid():
       serializer.save()
       return Response(serializer.data)  
    return Response(status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PUT'])
def updateItem(request, pk):  
    try:
        instance = Games.objects.get(pk=pk)
    except Games.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    serializer = GameSerializer(instance, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)  
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def deleteItem(request, pk):
    try:
        instance = Games.objects.get(pk=pk)
    except Games.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    instance.delete()
    return Response (status=status.HTTP_400_BAD_REQUEST)


    
 




