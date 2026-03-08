from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Grocery
from .serializers import GrocerySerializer


class GroceryListCreate(APIView):

    def get(self, request):
        items = Grocery.objects.all()
        serializer = GrocerySerializer(items, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = GrocerySerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GroceryDetail(APIView):

    def get_object(self, pk):
        try:
            return Grocery.objects.get(pk=pk)
        except Grocery.DoesNotExist:
            return None

    def get(self, request, pk):
        item = self.get_object(pk)
        serializer = GrocerySerializer(item)
        return Response(serializer.data)

    def put(self, request, pk):
        item = self.get_object(pk)
        serializer = GrocerySerializer(item, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):
        item = self.get_object(pk)
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)