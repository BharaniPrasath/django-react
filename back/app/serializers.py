from rest_framework.serializers import ModelSerializer
from django.contrib.auth import get_user_model

from . import models

class serProduct(ModelSerializer):
    class Meta:
        model=models.MobileProduct
        fields='__all__'