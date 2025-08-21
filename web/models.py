from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    
    class Meta:
        db_table= "user_author"
        verbose_name="author"
        verbose_name_plural="authors"
        ordering=["-id"]

    def __str__(self):
        return self.user.username

class Category(models.Model):
    name=models.CharField(max_length=255)
    



    class Meta:
        db_table="category"
        verbose_name="category"
        verbose_name_plural="categories"
        ordering=["-id"]

    def __str__(self):
        return self.name


class Tag(models.Model):

   title=models.CharField(max_length=255)

class Blog(models.Model):
    heading=models.CharField(max_length=255)
    descritption=models.CharField(max_length=255)
    long_des=models.CharField(max_length=255)
    author=models.ForeignKey(Author, on_delete=models.CASCADE)
    image=models.FileField(upload_to="category")
    tags=models.ManyToManyField(Tag)
    categorys=models.ForeignKey(Category, on_delete=models.CASCADE)
    date=models.DateField(auto_now=True)



    class Meta:
        db_table="blog"
        verbose_name="blog"
        verbose_name_plural="blogs"
        ordering=["-id"]

    def __str__(self):
        return self.heading



   
   
    




    













