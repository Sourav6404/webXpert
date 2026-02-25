from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

router = DefaultRouter()
router.register('projects', views.ProjectViewSet, basename='project')
router.register('team-members', views.TeamMemberViewSet, basename='team-member')

urlpatterns = [
    # Auth
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', views.LoginView.as_view(), name='login'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/profile/', views.ProfileView.as_view(), name='profile'),

    # Analytics
    path('analytics/', views.analytics, name='analytics'),

    # ML Page Suggester
    path('suggest-pages/', views.suggest_pages, name='suggest-pages'),

    # Projects & Team (router)
    path('', include(router.urls)),
]
