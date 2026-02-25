from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
import json


class UserManager(BaseUserManager):
    def create_user(self, email, name, password=None):
        if not email:
            raise ValueError('Email is required')
        email = self.normalize_email(email)
        user = self.model(email=email, name=name)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, password=None):
        user = self.create_user(email, name, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return self.email

    class Meta:
        db_table = 'users'


class Project(models.Model):
    FRONTEND_CHOICES = [
        ('react', 'React'),
        ('html', 'HTML/CSS'),
        ('nextjs', 'Next.js'),
    ]
    BACKEND_CHOICES = [
        ('django', 'Django'),
        ('nodejs', 'Node.js'),
    ]
    DB_CHOICES = [
        ('postgresql', 'PostgreSQL'),
        ('mysql', 'MySQL'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    project_name = models.CharField(max_length=255)
    prompt = models.TextField()
    pages = models.JSONField(default=list)
    frontend = models.CharField(max_length=50, choices=FRONTEND_CHOICES, default='react')
    backend = models.CharField(max_length=50, choices=BACKEND_CHOICES, default='django')
    database = models.CharField(max_length=50, choices=DB_CHOICES, default='postgresql')
    generated_code = models.JSONField(default=dict, blank=True)
    status = models.CharField(
        max_length=20,
        choices=[('draft', 'Draft'), ('generating', 'Generating'), ('done', 'Done'), ('error', 'Error')],
        default='draft'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    last_viewed = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.project_name} ({self.user.email})"

    class Meta:
        db_table = 'projects'
        ordering = ['-created_at']

    @property
    def tech_stack(self):
        return {
            'frontend': self.frontend,
            'backend': self.backend,
            'database': self.database,
        }


class TeamMember(models.Model):
    ROLE_CHOICES = [
        ('owner', 'Owner'),
        ('editor', 'Editor'),
        ('viewer', 'Viewer'),
    ]
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='team_members')
    name = models.CharField(max_length=255)
    email = models.EmailField(blank=True)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='viewer')
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.role} on {self.project.project_name}"

    class Meta:
        db_table = 'team_members'
