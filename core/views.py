from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from decimal import Decimal

from .models import Customer, Loan
from .serializers import RegisterSerializer, LoanSerializer
from .utils import calculate_monthly_installment, nearest_lakh


# ---------- Credit Score Logic ----------
def compute_credit_score(customer):
    score = 50  # Base score
    if customer.current_debt > customer.monthly_income * 12:
        score -= 20
    if customer.loans.filter(active=True).count() > 3:
        score -= 15
    if customer.monthly_income > 50000:
        score += 20
    return max(0, score)


# ---------- Register ----------
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

    def perform_create(self, serializer):
        cust = serializer.save()
        cust.approved_limit = nearest_lakh(cust.monthly_income * 36)
        cust.save()


# ---------- Check Eligibility ----------
class CheckEligibilityView(APIView):
    def post(self, request):
        customer_id = request.data.get("customer_id")
        loan_amount = float(request.data.get("loan_amount", 0))
        tenure = int(request.data.get("tenure", 0))
        interest_rate = float(request.data.get("interest_rate", 0))

        customer = get_object_or_404(Customer, id=customer_id)
        monthly_installment = calculate_monthly_installment(loan_amount, interest_rate, tenure)
        score = compute_credit_score(customer)

        corrected_interest = interest_rate
        approved = True

        if score <= 10:
            approved = False
        elif score <= 30 and interest_rate < 16:
            corrected_interest = 16
        elif score <= 50 and interest_rate < 12:
            corrected_interest = 12

        existing_emi_sum = sum(
            [float(l.monthly_repayment) for l in customer.loans.filter(active=True)]
        ) if customer.loans.exists() else 0.0

        if existing_emi_sum + monthly_installment > 0.5 * float(customer.monthly_income):
            approved = False

        return Response({
            "approved": approved,
            "corrected_interest_rate": corrected_interest,
            "monthly_installment": monthly_installment
        })
        

# ---------- Create Loan ----------
class CreateLoanView(APIView):
    def post(self, request):
        customer_id = request.data.get("customer_id")
        loan_amount = float(request.data.get("loan_amount", 0))
        tenure = int(request.data.get("tenure", 0))
        interest_rate = float(request.data.get("interest_rate", 0))

        customer = get_object_or_404(Customer, id=customer_id)
        monthly_installment = calculate_monthly_installment(loan_amount, interest_rate, tenure)
        score = compute_credit_score(customer)

        corrected_interest = interest_rate
        approved = True

        if score <= 10:
            approved = False
        elif score <= 30 and interest_rate < 16:
            corrected_interest = 16
        elif score <= 50 and interest_rate < 12:
            corrected_interest = 12

        existing_emi_sum = sum(
            [float(l.monthly_repayment) for l in customer.loans.filter(active=True)]
        ) if customer.loans.exists() else 0.0

        if existing_emi_sum + monthly_installment > 0.5 * float(customer.monthly_income):
            approved = False

        if not approved:
            return Response({"approved": False, "reason": "Not eligible"}, status=400)

        loan = Loan.objects.create(
            customer=customer,
            loan_amount=Decimal(str(loan_amount)),
            tenure=tenure,
            interest_rate=corrected_interest,
            monthly_repayment=Decimal(str(monthly_installment)),
            active=True,
            approved=True
        )

        if hasattr(customer, "current_debt"):
            customer.current_debt += Decimal(str(loan_amount))
            customer.save()

        return Response({
            "approved": True,
            "loan_id": loan.id,
            "monthly_installment": monthly_installment
        }, status=201)


# ---------- View Loans ----------
class ViewLoansView(APIView):
    def get(self, request, customer_id):
        customer = get_object_or_404(Customer, id=customer_id)
        loans = customer.loans.all()
        serializer = LoanSerializer(loans, many=True)
        return Response(serializer.data)
