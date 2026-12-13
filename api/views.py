import random

from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.views import APIView
from rest_framework import status
from rest_framework import viewsets

from django.core.exceptions import ObjectDoesNotExist

from .data_sources import PREDICTIONS, POEMS

"""
APIView
    # CRUD
    READ
    def get(self, request)
    CREATE
    def post(self, request)
    UPDATE
    def put(self, request)
    DELETE
    def delte(self, request)
    Paartion update
    def patch(self, request)

"""
from .serializers import ProductSerializer, ProductModelSerializer, CategoryModelSerializer
from .models import Product, Category


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductModelSerializer

    def get_queryset(self):
        products = super().get_queryset()

        order = self.request.query_params.get("order")

        if order == "asc":
            products = products.order_by("price")

        elif order == "desc":
            products = products.order_by("-price")

        return products
    def list(self, request, *args, **kwargs):
        print(request)
        return super().list(request, *args, **kwargs)

class ProductView(APIView):
    def get(self, request:Request, id):
        try:
            product = Product.objects.get(id=id)
            return Response({
                "status": status.HTTP_200_OK,
                "message":"Ok",
                "data":ProductSerializer(product).data
            }, status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({
                "status":status.HTTP_404_NOT_FOUND,
                "message":"Product not found",
                "data":None
            }, status.HTTP_404_NOT_FOUND)
            
    def put(self, request:Request, id):
        try:
            product = Product.objects.get(id=id)
            ser_prod = ProductSerializer(product, data=request.data)
            if ser_prod.is_valid(raise_exception=True):
                ser_prod.save()
                return Response({
                    'status': status.HTTP_200_OK,
                    "message":"Product successfuly was updated",
                    'data':ser_prod.data
                }, status=status.HTTP_200_OK)
            return Response({
                'status': status.HTTP_400_BAD_REQUEST,
                "message":"Bad Request",
                'data':ser_prod.errors
            }, status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({
                "status":status.HTTP_404_NOT_FOUND,
                "message":"Product not found",
                "data":None
            }, status.HTTP_404_NOT_FOUND)

class ProductListView(APIView):
    def get(self, request:Request):
        order = request.query_params.get("order", None)
        if order:
            products = Product.objects.all().order_by("price" if 'asc' in order else "-price")
        else: products = Product.objects.all()  
        ser_prod = ProductSerializer(products, many=True)
        return Response(ser_prod.data, status=status.HTTP_200_OK)
    
    def post(self, request:Request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({
                'status': status.HTTP_201_CREATED,
                "message":"Product successfuly was created",
                'data':serializer.data
                }, status=status.HTTP_201_CREATED)
        return Response({
            'status': status.HTTP_400_BAD_REQUEST,
            "message":"Bad Request",
            'data':serializer.errors
        }, status.HTTP_400_BAD_REQUEST)

class ExampleView(APIView):
    
    def get(self, request:Request):
        return Response({"username":"jack_nicolas", "email":"jacknicolas@django.com"},
                            status=status.HTTP_200_OK
                        )
        
    def post(self, request:Request):
        print("headers: ", request.content_type)
        print("POST: ", request.POST)
        print("body: ", request.data)
        r = Response()
        
        data = {
            "status": status.HTTP_200_OK,
            "message": "Ok",
            "data":request.data
        }
        
        r.data = data
        r.headers["Content-Type"]= request.content_type
        if request.data:
            body = request.data
            if body.get('name',None):
                r.headers["name"] = request.data['name']
        r.status_code = status.HTTP_200_OK
        # return Response({'status': status.HTTP_200_OK, 'message':'Ok'})
        return r

class CategoryListView(APIView):
    def get(self, request: Request):
        categories = Category.objects.all()
        serializer = CategoryModelSerializer(categories, many=True)
        return Response({
            "status": status.HTTP_200_OK,
            "message": "Ok",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def post(self, request: Request):
        serializer = CategoryModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": status.HTTP_201_CREATED,
                "message": "Category successfully created",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "status": status.HTTP_400_BAD_REQUEST,
            "message": "Bad Request",
            "data": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

class CategoryView(APIView):
    def get(self, request: Request, id):
        try:
            category = Category.objects.get(id=id)
            return Response({
                "status": status.HTTP_200_OK,
                "message": "Ok",
                "data": CategoryModelSerializer(category).data
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Category not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

    def put(self, request: Request, id):
        try:
            category = Category.objects.get(id=id)
            serializer = CategoryModelSerializer(category, data=request.data)

            if serializer.is_valid():
                serializer.save()
                return Response({
                    "status": status.HTTP_200_OK,
                    "message": "Category successfully updated",
                    "data": serializer.data
                }, status=status.HTTP_200_OK)

            return Response({
                "status": status.HTTP_400_BAD_REQUEST,
                "message": "Bad Request",
                "data": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Category not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request: Request, id):
        try:
            category = Category.objects.get(id=id)
            serializer = CategoryModelSerializer(category, data=request.data, partial=True)

            if serializer.is_valid():
                serializer.save()
                return Response({
                    "status": status.HTTP_200_OK,
                    "message": "Category partially updated",
                    "data": serializer.data
                }, status=status.HTTP_200_OK)

            return Response({
                "status": status.HTTP_400_BAD_REQUEST,
                "message": "Bad Request",
                "data": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Category not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request: Request, id):
        try:
            category = Category.objects.get(id=id)
            category.delete()
            return Response({
                "status": status.HTTP_204_NO_CONTENT,
                "message": "Category successfully deleted",
                "data": None
            }, status=status.HTTP_204_NO_CONTENT)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Category not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

# DRG ------------------------------------------------------------------------------------
class FortuneCookieView(APIView):
    def get(self, request: Request):
        prediction = random.choice(PREDICTIONS)

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Your prediction",
            "data": {
                "prediction": prediction
            }
        }, status=status.HTTP_200_OK)

class RandomNumberView(APIView):
    def get(self, request: Request):
        mode = request.query_params.get("mode", "single")

        if mode == "single":
            number = random.randint(1, 100)

            return Response({
                "status": status.HTTP_200_OK,
                "mode": "single",
                "data": {"number": number}
            }, status=status.HTTP_200_OK)

        elif mode == "range":
            try:
                min_val = int(request.query_params.get("min", 1))
                max_val = int(request.query_params.get("max", 100))

                if min_val > max_val:
                    return Response({
                        "status": status.HTTP_400_BAD_REQUEST,
                        "message": "min cannot be greater than max"
                    }, status=status.HTTP_400_BAD_REQUEST)

                number = random.randint(min_val, max_val)

                return Response({
                    "status": status.HTTP_200_OK,
                    "mode": "range",
                    "range": {"min": min_val, "max": max_val},
                    "data": {"number": number}
                }, status=status.HTTP_200_OK)

            except ValueError:
                return Response({
                    "status": status.HTTP_400_BAD_REQUEST,
                    "message": "min and max must be integers"
                }, status=status.HTTP_400_BAD_REQUEST)

        elif mode == "list":
            try:
                count = int(request.query_params.get("count", 5))
                min_val = int(request.query_params.get("min", 1))
                max_val = int(request.query_params.get("max", 100))

                if count < 1 or count > 100:
                    return Response({
                        "status": status.HTTP_400_BAD_REQUEST,
                        "message": "count must be between 1 and 100"
                    }, status=status.HTTP_400_BAD_REQUEST)

                if min_val > max_val:
                    return Response({
                        "status": status.HTTP_400_BAD_REQUEST,
                        "message": "min cannot be greater than max"
                    }, status=status.HTTP_400_BAD_REQUEST)

                numbers = [random.randint(min_val, max_val) for _ in range(count)]

                return Response({
                    "status": status.HTTP_200_OK,
                    "mode": "list",
                    "count": count,
                    "data": {"numbers": numbers}
                }, status=status.HTTP_200_OK)

            except ValueError:
                return Response({
                    "status": status.HTTP_400_BAD_REQUEST,
                    "message": "count, min and max must be integers"
                }, status=status.HTTP_400_BAD_REQUEST)

        return Response({
            "status": status.HTTP_400_BAD_REQUEST,
            "message": "Invalid mode. Use: single, range, or list"
        }, status=status.HTTP_400_BAD_REQUEST)

class RandomPoemView(APIView):
    def get(self, request: Request):
        author = request.query_params.get("author", "").strip()
        theme = request.query_params.get("theme", "").strip()

        filtered_poems = POEMS

        if author:
            filtered_poems = [
                p for p in filtered_poems
                if author.lower() in p["author"].lower()
            ]

        if theme:
            filtered_poems = [
                p for p in filtered_poems
                if theme.lower() == p["theme"].lower()
            ]

        if not filtered_poems:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "No poems found for the given criteria",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        selected_poem = random.choice(filtered_poems)

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Ok",
            "data": selected_poem
        }, status=status.HTTP_200_OK)

class PoemCatalogView(APIView):
    def get(self, request: Request):
        info_type = request.query_params.get("type", "").strip()
        author = request.query_params.get("author", "").strip()
        theme = request.query_params.get("theme", "").strip()

        if info_type == "authors":
            authors = sorted({p["author"] for p in POEMS})
            return Response({
                "status": status.HTTP_200_OK,
                "data": {"authors": authors}
            }, status=status.HTTP_200_OK)

        if info_type == "themes":
            themes = sorted({p["theme"] for p in POEMS})
            return Response({
                "status": status.HTTP_200_OK,
                "data": {"themes": themes}
            }, status=status.HTTP_200_OK)

        if author:
            titles = [
                p["title"] for p in POEMS
                if author.lower() in p["author"].lower()
            ]

            if not titles:
                return Response({
                    "status": status.HTTP_404_NOT_FOUND,
                    "message": f"No poems found for author: {author}"
                }, status=status.HTTP_404_NOT_FOUND)

            return Response({
                "status": status.HTTP_200_OK,
                "author": author,
                "data": {"titles": titles}
            }, status=status.HTTP_200_OK)

        if theme:
            titles = [
                p["title"] for p in POEMS
                if theme.lower() == p["theme"].lower()
            ]

            if not titles:
                return Response({
                    "status": status.HTTP_404_NOT_FOUND,
                    "message": f"No poems found for theme: {theme}"
                }, status=status.HTTP_404_NOT_FOUND)

            return Response({
                "status": status.HTTP_200_OK,
                "theme": theme,
                "data": {"titles": titles}
            }, status=status.HTTP_200_OK)

        return Response({
            "status": status.HTTP_400_BAD_REQUEST,
            "message": "Specify query parameter: ?type=authors, ?type=themes, ?author=<name>, or ?theme=<name>"
        }, status=status.HTTP_400_BAD_REQUEST)