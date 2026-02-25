from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, Project, TeamMember


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'created_at']


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['name', 'email', 'password']

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        from django.contrib.auth import authenticate
        user = authenticate(email=data['email'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Invalid email or password.")
        if not user.is_active:
            raise serializers.ValidationError("Account is disabled.")
        tokens = RefreshToken.for_user(user)
        return {
            'user': UserSerializer(user).data,
            'access': str(tokens.access_token),
            'refresh': str(tokens),
        }


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = ['id', 'project', 'name', 'email', 'role', 'added_at']
        read_only_fields = ['added_at']


class ProjectSerializer(serializers.ModelSerializer):
    team_members = TeamMemberSerializer(many=True, read_only=True)
    total_members = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id', 'project_name', 'prompt', 'pages',
            'frontend', 'backend', 'database',
            'generated_code', 'status', 'tech_stack',
            'created_at', 'last_viewed',
            'team_members', 'total_members',
        ]
        read_only_fields = ['generated_code', 'status', 'created_at', 'last_viewed', 'tech_stack']

    def get_total_members(self, obj):
        return obj.team_members.count()


class ProjectCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        # 'id' and 'status' are read_only — returned in the response so the
        # frontend can immediately call /projects/{id}/generate/
        fields = ['id', 'project_name', 'prompt', 'pages', 'frontend', 'backend', 'database', 'status']
        read_only_fields = ['id', 'status']

    def create(self, validated_data):
        user = self.context['request'].user
        return Project.objects.create(user=user, **validated_data)
