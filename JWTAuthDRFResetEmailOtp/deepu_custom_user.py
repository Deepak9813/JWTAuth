from django.db import models 
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager 
 
class UserManager(BaseUserManager): 
    def create_user(self, email, password=None, **extra_fields): 
        if not email: 
            raise ValueError("Email is required") 
        email = self.normalize_email(email) 
        user = self.model(email=email, **extra_fields) 
        user.set_password(password) 
        user.save() 
        return user 
 
    def create_superuser(self, email, password=None, **extra_fields): 
        extra_fields.setdefault("is_staff", True) 
        extra_fields.setdefault("is_superuser", True) 
        extra_fields.setdefault("is_active", True) 
        return self.create_user(email, password, **extra_fields) 
 
class User(AbstractBaseUser, PermissionsMixin):  
     #Note: email, full_name, tc, is_active, is_staff are my fields which I create now.   
    email = models.EmailField(unique=True)  
    full_name = models.CharField(max_length=200) 
    tc = models.BooleanField(default=False)  #tc = terms and conditions 
 
    is_active = models.BooleanField(default=True) 
    is_staff = models.BooleanField(default=False)  #is_staff ➔ means is_admin 
 
    objects = UserManager() 
 
    USERNAME_FIELD = "email"  #email baata login garna 
    REQUIRED_FIELDS = ["full_name", "tc"]  #for admin creation[i.e. these fields also ask when creating admin(superuser)] 
 
 
    class Meta: 
        db_table = "user" 
 
    def __str__(self): 
        return self.email 
    

    
        