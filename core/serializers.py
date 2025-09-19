from rest_framework import serializers
from .models import Customer, Loan

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ["id", "first_name", "last_name", "age", "monthly_income", "phone_number"]

class LoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Loan
        fields = "__all__"
