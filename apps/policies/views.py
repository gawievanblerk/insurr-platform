from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import PolicyType, PolicyHolder, Policy, PolicyBeneficiary
from .serializers import PolicyTypeSerializer, PolicyHolderSerializer, PolicySerializer, PolicyBeneficiarySerializer


class PolicyTypeViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for listing and retrieving policy types
    """
    queryset = PolicyType.objects.filter(active=True)
    serializer_class = PolicyTypeSerializer
    permission_classes = [permissions.IsAuthenticated]


class PolicyHolderViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing policy holders
    """
    queryset = PolicyHolder.objects.all()
    serializer_class = PolicyHolderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter policy holders based on user permissions"""
        if self.request.user.is_staff:
            return PolicyHolder.objects.all()
        return PolicyHolder.objects.filter(user=self.request.user)


class PolicyViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing insurance policies
    """
    queryset = Policy.objects.all()
    serializer_class = PolicySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter policies based on user permissions"""
        if self.request.user.is_staff:
            return Policy.objects.all().select_related('policy_holder', 'policy_type').prefetch_related('beneficiaries')
        return Policy.objects.filter(policy_holder__user=self.request.user).select_related('policy_holder', 'policy_type').prefetch_related('beneficiaries')
    
    @action(detail=True, methods=['get'])
    def beneficiaries(self, request, pk=None):
        """Get beneficiaries for a specific policy"""
        policy = self.get_object()
        beneficiaries = policy.beneficiaries.all()
        serializer = PolicyBeneficiarySerializer(beneficiaries, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get only active policies"""
        active_policies = self.get_queryset().filter(status='active')
        serializer = self.get_serializer(active_policies, many=True)
        return Response(serializer.data)


class PolicyBeneficiaryViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing policy beneficiaries
    """
    queryset = PolicyBeneficiary.objects.all()
    serializer_class = PolicyBeneficiarySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter beneficiaries based on user permissions"""
        if self.request.user.is_staff:
            return PolicyBeneficiary.objects.all()
        return PolicyBeneficiary.objects.filter(policy__policy_holder__user=self.request.user)