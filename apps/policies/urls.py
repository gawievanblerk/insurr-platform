from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PolicyTypeViewSet, PolicyHolderViewSet, PolicyViewSet, PolicyBeneficiaryViewSet

router = DefaultRouter()
router.register(r'policy-types', PolicyTypeViewSet)
router.register(r'policy-holders', PolicyHolderViewSet)
router.register(r'policies', PolicyViewSet)
router.register(r'beneficiaries', PolicyBeneficiaryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]