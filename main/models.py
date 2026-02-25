from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Customuser(AbstractUser):
    phone = models.CharField(max_length=15, blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile/', null=True, blank=True)
    def __str__(self):
        return self.username

class Home(models.Model):
    title = models.CharField(max_length=255)
    descriptions = models.TextField()
    home_image = models.ImageField(null=True, blank=True, upload_to="static/images/home")
    is_active = models.BooleanField(default=False)
    
    def save(self, *args, **kwargs):
        if self.is_active:
            Home.objects.exclude(pk=self.pk).update(is_active=False)
            super().save(*args, **kwargs)
            
    
    def __str__(self):
        return self.title
    
    
    
    
class About(models.Model):
    about_image = models.ImageField(null=True, blank=True, upload_to="static/images/about")
    welcome_word = models.CharField(max_length=255)
    list1= models.CharField(max_length=255)
    list2 = models.CharField(max_length=255)
    list3 = models.CharField(max_length=255)
    about_description = models.TextField()
    is_active = models.BooleanField(default=False)
    
    
    def save(self, *args, **kwargs):
        if self.is_active:
            About.objects.exclude(pk=self.pk).update(is_active=False)
            super().save(*args, **kwargs)
    
    def __str__(self):
        return self.welcome_word
    
    
    
        


class Menu(models.Model):
    select_category=[
        ('starters','Starters'),
        ('breakfast','Breakfast'),
        ('lunch','Lunch'),
        ('dinner','Dinner'),
    ]
    category = models.CharField(choices=select_category, max_length=255)
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    image = models.ImageField(null=True, blank=True, upload_to='static/images/menu')
    price = models.IntegerField()
 
    
    def __str__(self):
        return self.title
    
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Logo(models.Model):
    site_name=models.CharField(max_length=255)
    logo_image=models.ImageField(upload_to='logo/',null=True,blank=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.site_name
    
    


