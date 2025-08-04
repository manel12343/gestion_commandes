from django.contrib import admin
from .models import Tag
from .models import Produit
# Register your models here.
admin.site.register(Produit)
admin.site.register(Tag)
