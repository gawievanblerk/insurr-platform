from rest_framework import serializers
from .models import PolicyType, PolicyHolder, Policy, PolicyBeneficiary


class PolicyTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PolicyType
        fields = '__all__'


class PolicyHolderSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    age = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = PolicyHolder
        fields = '__all__'
        read_only_fields = ('policy_number', 'created_at', 'updated_at')


class PolicyBeneficiarySerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    benefit_amount = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    
    class Meta:
        model = PolicyBeneficiary
        fields = '__all__'


class PolicySerializer(serializers.ModelSerializer):
    policy_holder_name = serializers.CharField(source='policy_holder.full_name', read_only=True)
    policy_type_name = serializers.CharField(source='policy_type.name', read_only=True)
    annual_premium = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    days_until_expiry = serializers.IntegerField(read_only=True)
    beneficiaries = PolicyBeneficiarySerializer(many=True, read_only=True)
    
    class Meta:
        model = Policy
        fields = '__all__'
        read_only_fields = ('policy_number', 'premium_amount', 'created_at', 'updated_at')