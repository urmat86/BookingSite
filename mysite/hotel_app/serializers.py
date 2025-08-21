from .models import *
from rest_framework import serializers

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model=Country
        fields=['country_name']

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields='__all__'


class UserProfileHotelSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields=['first_name','last_name','role']

class UserProfileCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields=['first_name']

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model=City
        fields=['city_name']

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model=Service
        fields=['service_name','service_image']


class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model=HotelImage
        fields=['hotel_image']


class HotelListSerializer(serializers.ModelSerializer):
    country=CountrySerializer(read_only=True)
    city=CitySerializer(read_only=True)
    hotel_images=HotelImageSerializer(many=True,read_only=True)
    class Meta:
        model=Hotel
        fields=['id','hotel_images','country','city','hotel_name',]

class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model=RoomImage
        fields=['room_image']

class RoomListSerializer(serializers.ModelSerializer):
    room_images=RoomImageSerializer(many=True,read_only=True)
    class Meta:
        model=Room
        fields=['id','room_images','room_status','room_type','price','room_number']

class ReviewSerializer(serializers.ModelSerializer):
    user=UserProfileCommentSerializer()
    class Meta:
        model=Review
        fields=['user','comment','stars']

class HotelDetailSerializer(serializers.ModelSerializer):
    country=CountrySerializer(read_only=True)
    city=CitySerializer(read_only=True)
    service=ServiceSerializer(many=True)
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    owner=UserProfileHotelSerializer()
    hotel_rooms=RoomListSerializer(many=True,read_only=True)
    comments=ReviewSerializer(many=True,read_only=True)
    get_avg_review=serializers.SerializerMethodField()
    get_count_people=serializers.SerializerMethodField()



    class Meta:
        model=Hotel
        fields=['hotel_images','country','city','hotel_name','hotel_stars','street','postal_index',
                'service','description','owner','hotel_rooms','comments','get_avg_review','get_count_people']

    def get_avg_review(self,obj):
        return obj.get_avg_review()

    def get_count_people(self,obj):
        return obj.get_count_people()


class RoomDetailSerializer(serializers.ModelSerializer):
    room_images=RoomImageSerializer(many=True,read_only=True)
    class Meta:
        model=Room
        fields=['room_images','room_status','room_type','price','room_number','room_description']



class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model=Booking
        fields='__all__'


class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model=Favorite
        fields='__all__'


class FavoriteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model=FavoriteItem
        fields='__all__'


class HotelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model=Hotel
        fields='__all__'


