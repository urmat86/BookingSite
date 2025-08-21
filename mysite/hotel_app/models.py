from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator,MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class Country(models.Model):
    country_image=models.ImageField(upload_to='country_images')
    country_name=models.CharField(max_length=32,unique=True)

    def __str__(self):
        return self.country_name

class UserProfile(AbstractUser):
    country=models.ForeignKey(Country,on_delete=models.CASCADE, null=True, blank=True)
    user_image=models.ImageField(upload_to='user_images',null=True,blank=True)
    age=models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                     MaxValueValidator(70)],
                                                    null=True,blank=True)
    phone_number=PhoneNumberField(null=True,blank=True)
    ROLE_CHOICES=(
        ('client','client'),
        ('owner','owner')

    )
    role=models.CharField(max_length=16,choices=ROLE_CHOICES,default='client')
    created_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name},{self.last_name},{self.role}'

class City(models.Model):
    city_image=models.ImageField(upload_to='city_images')
    city_name=models.CharField(max_length=16,unique=True)

    def __str__(self):
        return self.city_name

class Service(models.Model):
    service_image=models.ImageField(upload_to='service_images')
    service_name=models.CharField(max_length=32)

    def __str__(self):
        return self.service_name

class Hotel(models.Model):
    hotel_name=models.CharField(max_length=64)
    city=models.ForeignKey(City,on_delete=models.CASCADE)
    country=models.ForeignKey(Country,on_delete=models.CASCADE,related_name='country_hotel')
    hotel_stars=models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                             MaxValueValidator(5)])
    street=models.CharField(max_length=100)
    postal_index=models.PositiveSmallIntegerField()
    service=models.ManyToManyField(Service)
    description=models.TextField()
    owner=models.ForeignKey(UserProfile,on_delete=models.CASCADE)


    def get_avg_review(self):
        score=self.comments.all()
        if score.exists():
            return round(sum([i.stars for i in score])/score.count(),2)
        return 0

    def get_count_people(self):
        return self.comments.count()


    def __str__(self):
        return self.hotel_name


class HotelImage(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='hotel_images')
    hotel_image=models.ImageField(upload_to='hotel_images')

    def __str__(self):
        return f'{self.hotel},{self.hotel_image}'

class Room(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='hotel_rooms')
    room_number=models.IntegerField()
    price=models.PositiveIntegerField(default=0)
    TYPE_CHOICES=(
        ('люкс','люкс'),
        ('полулюкс','полулюкс'),
        ('эконом','эконом'),
        ('семейный','семейный'),
        ('одноместный','одноместный')
    )
    room_type=models.CharField(choices=TYPE_CHOICES,)
    STATUS_CHOICES=(
          ('забронирован','забронирован'),
          ('занят','занят'),
          ('свободен','свободен')
    )
    room_status=models.CharField(choices=STATUS_CHOICES)
    room_description=models.TextField()

    def __str__(self):
        return f'{self.hotel},{self.room_number}'

class RoomImage(models.Model):
    room=models.ForeignKey(Room,on_delete=models.CASCADE,related_name='room_images')
    room_image=models.ImageField(upload_to='room_images')

    def __str__(self):
        return f'{self.room},{self.room_image}'


class Booking(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE)
    room=models.ForeignKey(Room,on_delete=models.CASCADE)
    user=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    check_in=models.DateField()
    check_out=models.DateField()

    def __str__(self):
        return f'{self.hotel},{self.user}'


class Review(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='comments')
    user=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='user')
    comment=models.TextField()
    stars=models.PositiveSmallIntegerField(choices=[(i,str(i)) for i in range(1, 11)])

    def __str__(self):
        return f'{self.hotel},{self.user},{self.stars}'

class Favorite(models.Model):
    user=models.OneToOneField(UserProfile,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'

class FavoriteItem(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE)
    favorite=models.ForeignKey(Favorite,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.hotel},{self.favorite}'


















