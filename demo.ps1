# Step 1: Register a new customer
Write-Host "`n=== STEP 1: Register Customer ==="
$body = @{
  first_name = "Ravi"
  last_name = "Kumar"
  age = 25
  monthly_income = 20000
  phone_number = "9876543210"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/register/" -Method Post -Body $body -ContentType "application/json"
$response
$customerId = $response.id

# Step 2: Check Eligibility
Write-Host "`n=== STEP 2: Check Eligibility ==="
$body = @{
  customer_id = $customerId
  loan_amount = 100000
  tenure = 24
  interest_rate = 10
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/check-eligibility/" -Method Post -Body $body -ContentType "application/json"
$response

# Step 3: Create Loan
Write-Host "`n=== STEP 3: Create Loan ==="
$body = @{
  customer_id = $customerId
  loan_amount = 100000
  tenure = 24
  interest_rate = 10
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/create-loan/" -Method Post -Body $body -ContentType "application/json"
$response
$loanId = $response.loan_id

# Step 4: View Loans
Write-Host "`n=== STEP 4: View Loans ==="
$response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/view-loans/$customerId/" -Method Get
$response
