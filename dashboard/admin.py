from django.contrib import admin
from .models import Product, Order




admin.site.site_header ='KHATIBU & Sons Ltd-COLLECTION dashboard'
admin.site.site_title = 'Inventory Admin'
admin.site.index_title = 'Welcome to Inventory Dashboard'

class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'quantity', 'price','date_added']   # columns to show
    list_filter = ['name','category','date_added']                          # filter sidebar
    search_fields = ['name']                        # search bar
    ordering = ['name','-date_added']                             # default sort

# Register your models here.
admin.site.register(Product,ProductAdmin)
admin.site.register(Order)


