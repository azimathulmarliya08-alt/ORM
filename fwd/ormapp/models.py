from django.db import models
from django.contrib import admin
class swiggy(models.Model):
    mid=models.IntegerField()
    mname=models.CharField(max_length=100)
    collection=models.IntegerField()
    locationear=models.CharField()
    rating=models.FloatField()

class swiggyAdmin(admin.ModelAdmin):
    list_display=('mid','mname','collection','locationear','rating')