from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Car(models.Model):
    name = models.CharField(max_length=255)
    colour = models.CharField(max_length=100)
    year = models.IntegerField()
    photo = models.ImageField(blank=True, null=True, upload_to='image/')
    upload_at = models.DateTimeField(auto_now_add=True)
    on_sale = models.BooleanField(default=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)


    def __str__(self):
        return self.name

    




