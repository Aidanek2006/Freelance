from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField



class Skill(models.Model):
    skill_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.skill_name


class UserProfile(AbstractUser):
     phone_number = PhoneNumberField(null=True, blank=True)
     bio = models.TextField(null=True, blank=True)
     skills = models.ManyToManyField(Skill, blank=True)
     avatar = models.ImageField(upload_to='user_image/', null=True, blank=True)
     ROLE_CHOICES = (
         ('admin', 'Admin'),
         ('client', 'Client'),
         ('freelancer', 'Freelancer'),
)
     role = models.CharField(max_length=64, choices=ROLE_CHOICES, default='admin')

     def __str__(self):
         return f"{self.username} ({self.role})"


class Social_links(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='social_links')
    social_links = models.URLField()

    def __str__(self):
        return f"{self.user.username} - {self.social_links}"


class Category(models.Model):
    category_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.category_name


class Project(models.Model):
    title = models.CharField(max_length=64)
    description = models.TextField(null=True, blank=True)
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    deadline = models.DateField()
    STATUS_CHOICES = (
        ('open', 'open'),
        ('in_progress', 'in_progress'),
        ('completed', 'completed'),
        ('cancelled', 'cancelled'),
)
    status = models.CharField(choices=STATUS_CHOICES, max_length=64, default='open')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    skills_required = models.ManyToManyField(Skill, blank=True)
    client = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Offer(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    freelancer = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    message = models.TextField()
    proposed_budget = models.DecimalField(max_digits=10, decimal_places=2)
    proposed_deadline = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Offer by {self.freelancer.username} on {self.project.title}"


class Review(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    reviewer = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_review')
    target = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(1, str(i))for i in range(1, 6)])
    comment = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reviewer.username} → {self.target.username} ({self.rating})"

