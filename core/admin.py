from django.contrib import admin
from .models import Customer, Loan

class CustomerAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "age", "monthly_income", "phone_number")
    search_fields = ("first_name", "last_name", "phone_number")

class LoanAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "loan_amount", "tenure", "interest_rate", "approved", "monthly_repayment")
    search_fields = ("customer__first_name", "customer__last_name")
    list_filter = ("approved", "interest_rate", "tenure")

admin.site.register(Customer, CustomerAdmin)
admin.site.register(Loan, LoanAdmin)
