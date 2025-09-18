from django.contrib import admin
from .models import Student
admin.site.register(Student)
# Register your models here.
admin.site.site_header = "Campus Connect Portal"
admin.site.site_title = "Student Portal"
admin.site.index_title = "Student Administration Panel"