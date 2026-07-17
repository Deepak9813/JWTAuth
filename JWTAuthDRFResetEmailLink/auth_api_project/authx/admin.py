from django.contrib import admin
from authx.models import User
# Register your models here.

@admin.register(User)
class UserModelAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name", "email", "tc"]