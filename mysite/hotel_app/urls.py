from django.urls import path,include
from rest_framework import routers
from .views import (CountryViewSet,UserProfileViewSet,CityViewSet,ServiceViewSet,
                    HotelListAPIView,HotelImageViewSet,RoomListAPIView,RoomImageViewSet,
                    BookingViewSet,ReviewViewSet,FavoriteViewSet,FavoriteItemViewSet,
                    HotelDetailAPIView,RoomDetailAPIView,HotelCreateAPIView,HotelEditeAPIView,
                    RegisterView,CustomLoginView,LogoutView)

router=routers.SimpleRouter()
router.register(f'country',CountryViewSet,basename='country')
router.register(f'users',UserProfileViewSet,basename='users')
router.register(f'city',CityViewSet,basename='city')
router.register(f'service',ServiceViewSet,basename='service')
router.register(f'hotel_images',HotelImageViewSet,basename='hotel_images')
router.register(f'room_images',RoomImageViewSet,basename='room_images')
router.register(f'booking',BookingViewSet,basename='booking')
router.register(f'reviews',ReviewViewSet,basename='reviews')
router.register(f'favorite',FavoriteViewSet,basename='favorite')
router.register(f'favorite_items',FavoriteItemViewSet,basename='favorite_items')


urlpatterns =[
    path('',include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('hotel/',HotelListAPIView.as_view(),name='hotel_list'),
    path('hotel/<int:pk>/',HotelDetailAPIView.as_view(),name='hotel_detail'),
    path('room/',RoomListAPIView.as_view(),name='room_list'),
    path('room/<int:pk>/',RoomDetailAPIView.as_view(),name='room_detail'),
    path('hotels/create/', HotelCreateAPIView.as_view(),name ='hotel_create'),
    path('hotels/create/<int:pk>/',HotelEditeAPIView.as_view(),name='hotel_edite'),




]