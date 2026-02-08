from django.contrib import admin
from .models import Student




class StudentAdmin(admin.ModelAdmin):
    
    display_list = ("id" ,"name" ,"age" ,"email")
    
    filter_list = ("name")
    
    serch_filter = ("name" ,"email")
    
    
    
    
admin.site.register(Student)
