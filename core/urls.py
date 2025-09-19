from django.urls import path
from .views import RegisterView, CheckEligibilityView, CreateLoanView, ViewLoansView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("check-eligibility/", CheckEligibilityView.as_view(), name="check-eligibility"),
    path("create-loan/", CreateLoanView.as_view(), name="create-loan"),
    path("view-loans/<int:customer_id>/", ViewLoansView.as_view(), name="view-loans"),
]
