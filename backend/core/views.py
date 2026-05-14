from rest_framework import generics, status, viewsets, permissions
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.http import HttpResponse
from django.utils import timezone
from .models import Project, TeamMember, User
from .serializers import (
    RegisterSerializer, LoginSerializer, UserSerializer,
    ProjectSerializer, ProjectCreateSerializer, TeamMemberSerializer
)
from .generator import generate_project_code


# ── Auth Views ───────────────────────────────────────────────────────────────

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        tokens = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'access': str(tokens.access_token),
            'refresh': str(tokens),
            'message': 'Registration successful',
        }, status=status.HTTP_201_CREATED)


class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


# -- Page Suggestion (ML Model) ------------------------------------------------

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def suggest_pages(request):
    """Instantly suggest pages using keyword rules — no ML model needed."""
    prompt = request.data.get('prompt', '').strip().lower()

    if not prompt:
        return Response({'pages': ['home', 'about', 'contact', 'auth'], 'source': 'default'})

    pages = set()

    # Always include home
    pages.add('home')

    # Auth / Login / Signup
    if any(k in prompt for k in ['login', 'sign', 'auth', 'account', 'user', 'register', 'member', 'profile', 'password']):
        pages.add('auth')

    # About / Team
    if any(k in prompt for k in ['about', 'team', 'company', 'who we are', 'story', 'mission', 'founders', 'staff']):
        pages.add('about')

    # Contact / Support
    if any(k in prompt for k in ['contact', 'support', 'help', 'reach', 'inquiry', 'feedback', 'form']):
        pages.add('contact')

    # Pricing / Plans
    if any(k in prompt for k in ['pricing', 'plan', 'subscription', 'tier', 'payment', 'stripe', 'billing', 'paid', 'free trial', 'saas']):
        pages.add('pricing')

    # Blog / News / Articles
    if any(k in prompt for k in ['blog', 'article', 'news', 'post', 'write', 'content', 'magazine', 'newsletter']):
        pages.add('blog')

    # Portfolio / Gallery / Works
    if any(k in prompt for k in ['portfolio', 'gallery', 'showcase', 'works', 'projects', 'creative', 'design', 'photography', 'art']):
        pages.add('portfolio')

    # Services / Features / Solutions
    if any(k in prompt for k in ['service', 'feature', 'solution', 'offering', 'agency', 'consulting', 'freelance']):
        pages.add('services')

    # Dashboard / Admin panel
    if any(k in prompt for k in ['dashboard', 'admin', 'panel', 'analytics', 'manage', 'saas', 'platform', 'control']):
        pages.add('dashboard')

    # Products / Shop / Store
    if any(k in prompt for k in ['product', 'shop', 'store', 'cart', 'ecommerce', 'marketplace', 'sell', 'buy', 'catalog', 'inventory']):
        pages.add('products')

    # FAQ
    if any(k in prompt for k in ['faq', 'question', 'answer', 'help center', 'knowledge']):
        pages.add('faq')

    # Make sure we have at least 3 sensible pages
    if len(pages) < 3:
        pages.update(['about', 'contact'])

    return Response({'pages': sorted(pages), 'source': 'rules'})


# -- Project Views -------------------------------------------------------------

class ProjectViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ProjectCreateSerializer
        return ProjectSerializer

    def get_queryset(self):
        qs = Project.objects.filter(user=self.request.user)
        search = self.request.query_params.get('search')
        if search:
            qs = qs.filter(project_name__icontains=search)
        return qs

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.last_viewed = timezone.now()
        instance.save(update_fields=['last_viewed'])
        return super().retrieve(request, *args, **kwargs)

    @action(detail=True, methods=['post'], url_path='generate')
    def generate(self, request, pk=None):
        """Generate code for a project and store it."""
        project = self.get_object()
        project.status = 'generating'
        project.save(update_fields=['status'])

        try:
            files, zip_bytes = generate_project_code(project)
            project.generated_code = files
            project.status = 'done'
            project.save(update_fields=['generated_code', 'status'])
            return Response({
                'message': 'Project generated successfully.',
                'status': 'done',
                'file_count': len(files),
                'files': list(files.keys()),
            })
        except Exception as e:
            project.status = 'error'
            project.save(update_fields=['status'])
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @action(detail=True, methods=['get'], url_path='download')
    def download(self, request, pk=None):
        """Stream the generated ZIP file for download."""
        project = self.get_object()
        if project.status != 'done' or not project.generated_code:
            return Response(
                {'error': 'Project has not been generated yet. Run /generate first.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        _, zip_bytes = generate_project_code(project)
        filename = f"{project.project_name.replace(' ', '_')}.zip"
        response = HttpResponse(zip_bytes, content_type='application/zip')
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        return response

    @action(detail=True, methods=['get'], url_path='preview')
    def preview(self, request, pk=None):
        """Return file tree and code content for preview."""
        project = self.get_object()
        if not project.generated_code:
            return Response({'error': 'Generate the project first.'}, status=400)
        return Response({
            'project_name': project.project_name,
            'files': project.generated_code,
        })


# ── Analytics ─────────────────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def analytics(request):
    user = request.user
    projects = Project.objects.filter(user=user)
    monthly = {}
    for p in projects:
        key = p.created_at.strftime('%Y-%m')
        monthly[key] = monthly.get(key, 0) + 1
    chart_data = [{'month': k, 'count': v} for k, v in sorted(monthly.items())]
    return Response({
        'total_websites': projects.count(),
        'total_projects': projects.count(),
        'done_count': projects.filter(status='done').count(),
        'chart_data': chart_data,
    })


# ── Team Members ──────────────────────────────────────────────────────────────

class TeamMemberViewSet(viewsets.ModelViewSet):
    serializer_class = TeamMemberSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return TeamMember.objects.filter(project__user=self.request.user)
