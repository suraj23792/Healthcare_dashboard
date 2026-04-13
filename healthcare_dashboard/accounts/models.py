 
from django.db import models
from django.contrib.auth.models import User

# Choices ko class ke bahar ya andar kahin bhi rakh sakte hain, 
# lekin readability ke liye upar rakhna sahi hai.
ROLE_CHOICES = [
    ('admin', 'Admin'),
    ('doctor', 'Doctor'),
    ('patient', 'Patient'),
    ('staff', 'Staff'),
]

class UserProfile(models.Model):
    # OneToOneField: Har User ka sirf ek Profile hoga
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='profile'
    )
    role = models.CharField(
        max_length=20, 
        choices=ROLE_CHOICES, 
        default='patient'
    )
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    
    # Yaad rahe: ImageField ke liye 'Pillow' library install karni padegi
    # Command: pip install Pillow
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Agar user ka full name nahi hai, toh username dikhayega
        name = self.user.get_full_name() or self.user.username
        return f"{name} ({self.get_role_display()})"
