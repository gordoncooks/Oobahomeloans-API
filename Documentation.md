# Ooba Home Loans API - Documentation

This document covers each calculator endpoint in detail, including parameters, validation rules, and expected output.

## Dependencies Used

| Module | Source | Purpose |
|---|---|---|
| `requests` | Third-party (>=2.33.1) | Sending HTTP POST requests to the Ooba API |
| `json` | Python standard library | Parsing double-encoded JSON responses |
| `datetime` | Python standard library | Date format validation and range checking |
| `time` | Python standard library | Measuring execution time via the `timer_dec` decorator |

---

## Utilities

### timer_dec

A decorator applied to all calculator functions that measures and prints the execution time of each call.

```python
@timer_dec
def BondRepaymentCalculator(...):
    ...
```

**Console output example:**

```
BondRepaymentCalculator time : 0.3521 seconds
```

### returnApiAsDict

A helper function used internally by all calculator functions. It sends a POST request to the Ooba API and returns the parsed response as a Python dictionary. The API returns double-encoded JSON so the response is parsed twice.

```python
def returnApiAsDict(payload: dict) -> dict:
    ...
```

---

## Table of Contents

- [BondAffordabilityCalculator](#bondaffordabilitycalculator)
- [BondRepaymentCalculator](#bondrepaymentcalculator)
- [TransferCostCalculator](#transfercostcalculator)
- [ExtraPaymentsCalculator](#extrapaymentscalculator)
- [DepositSavingsCalculator](#depositsavingscalculator)
- [AmortisationCalculator](#amortisationcalculator)

---

## BondAffordabilityCalculator

Calculate the home loan you qualify for and how much you can expect to pay monthly on your bond repayments.

### Parameters

| Parameter | Type | Description |
|---|---|---|
| `grossMonthlyIncome` | `int` | Gross monthly income before deductions |
| `nettMonthlyIncome` | `int` | Net monthly income after deductions |
| `totalMonthlyExpenses` | `int` | Total monthly expenses |
| `yearsToRepay` | `int` | Number of years to repay the bond |
| `interestRate` | `float` | Annual interest rate as a percentage |

### Validation Rules

- All parameters must be greater than or equal to 0

### Example Call

```python
result = BondAffordabilityCalculator(500000, 42000, 15000, 20, 10.25)
```

### Expected Output

```python
{
    'qualifiedAmountGrossIncome': 15280498.0,
    'qualifiedAmountNetSurplusIncome': 2750490.0,
    'errorMessageList': None,
    'bondRepaymentCalculationDTO': {
        'totalMonthlyRepaymentAmount': 27000.0,
        'totalLoanAmount': 6480000.77,
        'errorMessageList': None
    }
}
```

### Output Field Descriptions

| Field | Description |
|---|---|
| `qualifiedAmountGrossIncome` | Maximum loan amount based on gross income |
| `qualifiedAmountNetSurplusIncome` | Maximum loan amount based on net surplus income |
| `errorMessageList` | List of errors from the API, null if none |
| `bondRepaymentCalculationDTO.totalMonthlyRepaymentAmount` | Estimated monthly repayment amount |
| `bondRepaymentCalculationDTO.totalLoanAmount` | Total loan amount over the full term |
| `bondRepaymentCalculationDTO.errorMessageList` | List of errors from the repayment calculation, null if none |

---

## BondRepaymentCalculator

Insert your property purchase price to calculate your total monthly bond repayments.

### Parameters

| Parameter | Type | Description |
|---|---|---|
| `purchasePrice` | `int` | Full purchase price of the property |
| `deposit` | `int` | Deposit amount being paid upfront |
| `yearsToRepay` | `int` | Number of years to repay the bond |
| `interestRate` | `float` | Annual interest rate as a percentage |

### Validation Rules

- `purchasePrice` must be greater than or equal to 0
- `deposit` must be greater than or equal to 0
- `yearsToRepay` must be one of: `5`, `10`, `15`, `20`, `25`, `30`
- `interestRate` must be greater than or equal to 0

### Example Call

```python
result = BondRepaymentCalculator(2500000, 1300000, 5, 10.6)
```

### Expected Output

```python
{
    'totalMonthlyRepaymentAmount': 25852.17,
    'totalLoanAmount': 1551129.96,
    'errorMessageList': None
}
```

### Output Field Descriptions

| Field | Description |
|---|---|
| `totalMonthlyRepaymentAmount` | Monthly repayment amount in Rands |
| `totalLoanAmount` | Total amount repaid over the full term |
| `errorMessageList` | List of errors from the API, null if none |

---

## TransferCostCalculator

Calculate your bond registration and property transfer costs.

### Parameters

| Parameter | Type | Description |
|---|---|---|
| `purchasePrice` | `int` | Full purchase price of the property |
| `loanAmount` | `int` | Amount being bonded |
| `naturalOfStatus` | `str` | Nature of the property title |
| `sellerRegisteredForVAT` | `bool` | Whether the seller is VAT registered |
| `statusOfPurchase` | `str` | Legal status of the purchaser |

### Validation Rules

- `purchasePrice` must be greater than or equal to 0
- `loanAmount` must be greater than or equal to 0
- `naturalOfStatus` must be one of: `"Sectional"`, `"Freehold"`
- `sellerRegisteredForVAT` must be a `bool` type (`True` or `False`)
- `statusOfPurchase` must be one of: `"Natural Person"`, `"Company"`, `"Closed Corporation"`, `"Trust"`

### Example Call

```python
result = TransferCostCalculator(2000000, 1300000, 'Sectional', True, 'Natural Person')
```

### Expected Output

```python
{
    'bondCosts': {
        'bondRegistrationCost': 33890.5,
        'bondInitiationFee': 6037.5,
        'postAndPetties': 2485.0,
        'deedsOfficeFee': 1738.0,
        'totalBondCosts': 44151.0
    },
    'transferCosts': {
        'transferCosts': 40963.0,
        'postAndPetties': 2485.0,
        'deedsOfficeFee': 1738.0,
        'totalTransferCosts': 45186.0,
        'transferDuty': 0.0
    },
    'totalCosts': 89337.0,
    'errorMessageList': None
}
```

### Output Field Descriptions

| Field | Description |
|---|---|
| `bondCosts.bondRegistrationCost` | Bond registration attorney fee |
| `bondCosts.bondInitiationFee` | Bank bond initiation fee |
| `bondCosts.postAndPetties` | Bond postage and petties fee |
| `bondCosts.deedsOfficeFee` | Bond deeds office registration fee |
| `bondCosts.totalBondCosts` | Total of all bond related costs |
| `transferCosts.transferCosts` | Transfer attorney fee |
| `transferCosts.postAndPetties` | Transfer postage and petties fee |
| `transferCosts.deedsOfficeFee` | Transfer deeds office fee |
| `transferCosts.totalTransferCosts` | Total of all transfer related costs |
| `transferCosts.transferDuty` | Transfer duty payable to SARS |
| `totalCosts` | Grand total of all bond and transfer costs |
| `errorMessageList` | List of errors from the API, null if none |

---

## ExtraPaymentsCalculator

Calculate your savings on your total home loan cost by paying a little extra into your bond.

### Parameters

| Parameter | Type | Description |
|---|---|---|
| `currentBondDebt` | `int` | Current outstanding bond balance |
| `monthlyRepayment` | `int` | Current fixed monthly repayment amount |
| `onceOffPayment` | `int` | Once-off lump sum extra payment (0 for none) |
| `recurringOverpayment` | `int` | Additional recurring monthly overpayment (0 for none) |
| `remainingBondTerm` | `int` | Remaining years left on the bond |
| `annualInterestRate` | `float` | Annual interest rate as a percentage |

### Validation Rules

- `currentBondDebt` must be greater than or equal to 0
- `monthlyRepayment` must be greater than or equal to 0
- `onceOffPayment` must be greater than or equal to 0 (0 means no lump sum payment)
- `recurringOverpayment` must be greater than or equal to 0 (0 means no extra monthly payment)
- `remainingBondTerm` must be between 1 and 30
- `annualInterestRate` must be greater than or equal to 0

### Example Call

```python
result = ExtraPaymentsCalculator(300000, 14000, 50000, 1500, 30, 10.25)
```

### Expected Output

```python
{
    'totalMonthlyRepaymentAmount': 15500.0,
    'totalLoanAmount': 270149.89,
    'totalReductionInLoanAmount': 4719850.11,
    'totalReducedLoanTerm': 1.45,
    'errorMessageList': None
}
```

### Output Field Descriptions

| Field | Description |
|---|---|
| `totalMonthlyRepaymentAmount` | New total monthly repayment including overpayment |
| `totalLoanAmount` | Reduced total loan amount after extra payments |
| `totalReductionInLoanAmount` | Total saving on the loan amount |
| `totalReducedLoanTerm` | Reduced remaining loan term in years |
| `errorMessageList` | List of errors from the API, null if none |

---

## DepositSavingsCalculator

Calculate how much you need to save and for how long, in order to pay a deposit on your dream home.

### Parameters

| Parameter | Type | Description |
|---|---|---|
| `propertyValue` | `int` | Target property purchase price |
| `depositRequiredPercentage` | `float` | Required deposit as a percentage of the property value |
| `currentSavings` | `int` | Amount already saved towards the deposit |
| `dateDepositRequired` | `str` | Target date to have the deposit ready, in `YYYY-MM-DD` format |
| `savingsInterestRate` | `float` | Annual interest rate earned on savings |

### Validation Rules

- `propertyValue` must be greater than 0
- `depositRequiredPercentage` must be greater than 0
- `currentSavings` must be greater than or equal to 0
- `savingsInterestRate` must be greater than 0
- `dateDepositRequired` must be in `YYYY-MM-DD` format with zero-padded month and day
- `dateDepositRequired` year must not be in the past
- For the current year, only the next calendar month may be selected
- Future years allow any month

### Date Rules (example based on current month being April 2026)

| Date | Valid | Reason |
|---|---|---|
| `2025-05-01` | No | Year is in the past |
| `2026-04-15` | No | Current month not allowed |
| `2026-06-01` | No | Only next month allowed in current year |
| `2026-05-01` | Yes | Next month in current year |
| `2027-01-01` | Yes | Future year, any month allowed |
| `2026-5-1` | No | Must be zero-padded |

### Example Call

```python
result = DepositSavingsCalculator(1300000, 10, 250000, "2026-05-01", 7)
```

### Expected Output

```python
{
    'depositAmount': 130000.0,
    'totalSavingsRequiredAmount': -121458.33,
    'monthlySavingAmount': -121458.33,
    'errorMessageList': None
}
```

### Output Field Descriptions

| Field | Description |
|---|---|
| `depositAmount` | Total deposit amount required |
| `totalSavingsRequiredAmount` | Additional savings still needed (negative means current savings exceed the requirement) |
| `monthlySavingAmount` | Monthly amount to save to reach the deposit target (negative means target already met) |
| `errorMessageList` | List of errors from the API, null if none |

---

## AmortisationCalculator

Calculate what percentage of your payment goes towards paying off your bond and what percentage goes towards interest.

### Parameters

| Parameter | Type | Description |
|---|---|---|
| `totalLoanAmount` | `int` | Total loan amount |
| `interestRate` | `float` | Variable annual interest rate as a percentage |
| `fixedInterestRate` | `float` | Fixed annual interest rate as a percentage for the fixed term |
| `totalMonthsOfLoan` | `int` | Total loan term in months |
| `totalMonthsOfFixedTerm` | `int` | Number of months on the fixed interest rate |

### Validation Rules

- `totalLoanAmount` must be greater than or equal to 0
- `interestRate` must be greater than or equal to 0
- `fixedInterestRate` must be greater than or equal to 0
- `totalMonthsOfLoan` must be between 1 and 999
- `totalMonthsOfFixedTerm` must be between 0 and 24

### Example Call

```python
result = AmortisationCalculator(500000, 4.45, 7.8, 12, 12)
```

### Expected Output

```python
{
    'totalInterest': 'R 21,375.90',
    'formattedPaymentPeriodList': [
        {
            'periodNumber': 1,
            'interest': 'R 3,250.00',
            'outstandingBalance': 'R 459,802.01',
            'payment': 'R 43,447.99',
            'principle': 'R 40,197.99'
        },
        # ... one entry per month for the full loan term
    ],
    'errorMessageList': None,
    'base64String': None
}
```

### Output Field Descriptions

| Field | Description |
|---|---|
| `totalInterest` | Total interest paid over the full loan term, formatted as a Rand string |
| `formattedPaymentPeriodList` | List of monthly payment breakdowns for each period |
| `formattedPaymentPeriodList[].periodNumber` | The month number of the repayment |
| `formattedPaymentPeriodList[].interest` | Interest portion of the payment for that month |
| `formattedPaymentPeriodList[].outstandingBalance` | Remaining balance after the payment |
| `formattedPaymentPeriodList[].payment` | Total payment made that month |
| `formattedPaymentPeriodList[].principle` | Principal portion of the payment for that month |
| `errorMessageList` | List of errors from the API, null if none |
| `base64String` | Base64 encoded data, null if not applicable |

---

## Error Handling

All functions raise a `ValueError` for invalid parameter values, and a `TypeError` where the wrong data type is passed.

```python
try:
    result = BondRepaymentCalculator(2500000, 1300000, 50, 10.6)
except ValueError as e:
    print(e)
# ValueError: Invalid yearsToRepay '50'. Must be greater than 0 or less than 30.

try:
    result = TransferCostCalculator(2000000, 1300000, 'Sectional', 'yes', 'Natural Person')
except TypeError as e:
    print(e)
# TypeError: Invalid sellerRegisteredForVAT 'yes'. Must be a bool type.
```