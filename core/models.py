from django.db import models

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    phone_number = models.CharField(max_length=15)

    # 👇 add this line
    current_debt = models.DecimalField(max_digits=15, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Loan(models.Model):
    customer = models.ForeignKey(Customer, related_name="loans", on_delete=models.CASCADE)
    loan_amount = models.DecimalField(max_digits=15, decimal_places=2)
    tenure = models.IntegerField()
    interest_rate = models.FloatField()
    monthly_repayment = models.DecimalField(max_digits=15, decimal_places=2)
    active = models.BooleanField(default=True)
    approved = models.BooleanField(default=False)

    def __str__(self):
        return f"Loan {self.id} for {self.customer}"
