from django.db import models
from django.db.models.deletion import CASCADE
from django.db.models.fields.files import ImageField

# class Register_users(models.Model):
#     User_name=models.CharField(max_length=200,null=False)
#     Email=models.EmailField()
#     password=models.CharField(max_length=100)
#     contact=models.CharField(max_length=100)

# 
# Create your models here.

class Movies(models.Model):
    movie_title=models.CharField(max_length=200,null=False)
    movie_actor=models.CharField(max_length=200,null=False)
    movie_general=models.CharField(max_length=300,null=False)
    movie_VJ=models.CharField(max_length=200)
    movie_cost=models.CharField(max_length=300)
    STATUS1_TYPE_CHOICES=[
        ('New','New'),
        ('Featured','Featured')
    ]

    movie_status1=models.CharField(max_length=300,null=False,choices=STATUS1_TYPE_CHOICES,default='New')
    STATUS2_TYPE_CHOICES=[
        ('Free','Free'),
        ('Paid','Paid')
    ]

    movie_status2=models.CharField(max_length=200,choices=STATUS2_TYPE_CHOICES)
    movie_release_date=models.DateField(auto_now_add=True)
    movie_image=models.ImageField(upload_to='pic')
    movie_video=models.FileField(upload_to='m_videos')

    def __str__(self):
        return self.movie_title


class Series(models.Model):
    serie_image=models.ImageField(upload_to='pic')
    

class Season(models.Model):
    description=models.CharField(max_length=1000)

class Episode(models.Model):
    episode_video=models.FileField(upload_to='s_videos')


class Carousel(models.Model):
    image_name=models.CharField(max_length=200)
    carousel_image=models.ImageField(upload_to='pic')

class Category(models.Model):
    category_name=models.CharField(max_length=200)








