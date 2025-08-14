from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.generics import CreateAPIView

import requests
from users.models import User
from users.serializers import UserSerializer


from faker import Faker

# class EXampleAPIView(CreateAPIView):
#     serializer_class = UserSerializer
#     permission_classes = []
#     authentication_classes = []
#     queryset = User.objects.filter(is_active=True)
#     model = User
#     lookup_field = "username"
#     pagination_class = object
#     filterset_class = object

#     def get_queryset(self):
#         deleted= self.request.query_params.get("deleted", False)
#         return super().get_queryset().filter(is_active=deleted)


#     def post(self, request, *args, **kwargs):
#        return super().post(request, *args, **kwargs)
#     def create(self, request, *args, **kwargs):
#         return super().create(request, *args, **kwargs)
    
#     def perform_create(self, serializer):
#         return super().perform_create(serializer)



# Function based
""" Class based views
        Generic api view
        APIView
        Viewset
        ModelViewSet
        ListAPIView, CreateAPIView, ListCreateAPIView RetrieveAPIView, UpdateAPIView, DestroyAPIView
"""

fake = Faker()

@api_view(["POST"])
def register(request):
    user_data = UserSerializer(data=request.data)
    user_data.is_valid(raise_exception=True)
    print(user_data.validated_data)
    if user_data.validated_data.get("is_superuser", False):
        User.objects.create_superuser(**user_data.validated_data)
    else:
        User.objects.create_user(is_active=False, **user_data.validated_data)
    return Response(data={"msg": "Hello, World!"}, status=status.HTTP_200_OK)



@api_view(["POST"])
def generate_words(request):
    count = request.data.get("count")
    word = request.data.get("word")

    if not count or not word:
        return Response({"error": "count va word kiritilishi shart!"}, status=status.HTTP_400_BAD_REQUEST)

    random_words = fake.words(10000)   
    if word[0].isupper():
        filtered = [w.capitalize() for w in random_words if w[0].upper() == word[0].upper()]
    else:
        filtered = [w for w in random_words if w[0].lower() == word[0].lower()]

    result = filtered[:count]
    return Response({"words": result}, status=status.HTTP_200_OK)


@api_view(["POST"])
def get_weather_by_country(request):
    # {
    #     "country":"Uzbekistan",
    #     "capital":"Namangan"
    # }
    country_name = request.data.get("country")
    capital_name = request.data.get("capital")
    # 1-qadam: Davlat poytaxti va koordinatasini olish
    country_url = f"https://restcountries.com/v3.1/name/{country_name}?fullText=true"
    country_data = requests.get(country_url).json()[0]

    # capital = country_data["capital"][0]
    capital = capital_name
    lat, lon = country_data[f"{capital}"]["latlng"]

    # 2-qadam: Ob-havo ma'lumotini olish
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )
    weather_data = requests.get(weather_url).json()
    current = weather_data["current"]

    return Response({
        "country": country_name,
        "capital": capital,
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"]
    })

