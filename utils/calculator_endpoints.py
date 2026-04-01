import requests
import json
import time
from datetime import datetime

URL = 'https://www.ooba.co.za/wp/wp-admin/admin-ajax.php'

# Decorator to time the execution of functions
def timer_dec(base_fn):
    def enhanced_fn(*args, **kwargs):
        start_time = time.time()
        result = base_fn(*args, **kwargs)
        end_time = time.time()
        print(f"\n{base_fn.__name__} time : {end_time - start_time} seconds")
        return result
    return enhanced_fn

# Helper function to send post requests and return data as a dictionary
def returnApiAsDict(payload : dict, URL = URL):
    """Send post requstes and return raw json data (string formate) and returns data in dictionary"""
    response = requests.post(URL, data=payload)
    data : dict = json.loads(response.json())
    return data

@timer_dec
def BondAffordabilityCalculator(grossMonthlyIncome: int, nettMonthlyIncome: int, totalMonthlyExpenses: int, yearsToRepay: int, interestRate: float):
    """Calculate the home loan you qualify for and how much you can expect to pay monthly on your bond repayments."""
    # validate data
    if grossMonthlyIncome < 0:
        raise ValueError(f"Invalid grossMonthlyIncome '{grossMonthlyIncome}'. Must be greater than 0.")
    
    if nettMonthlyIncome < 0:
        raise ValueError(f"Invalid pnetMonthlyIncome '{nettMonthlyIncome}'. Must be greater than 0.")
    
    if totalMonthlyExpenses < 0:
        raise ValueError(f"Invalid totalMonthlyExpenses '{totalMonthlyExpenses}'. Must be greater than 0.")
    
    if yearsToRepay not in [5, 10, 15, 20, 25, 30]:
        raise ValueError(f"Invalid yearsToRepay '{yearsToRepay}'. Must be one of [5, 10, 15, 20, 25, 30].")
    
    if interestRate < 0:
        raise ValueError(f"Invalid interestRate '{interestRate}'. Must be greater than 0.")

    # contruct and send request
    payload = {
        'action': 'get_bond_calc_results',
        'grossMonthlyIncome': grossMonthlyIncome,
        'nettMonthlyIncome': nettMonthlyIncome,
        'totalMonthlyExpenses': totalMonthlyExpenses,
        'yearsToRepay': yearsToRepay,
        'interestRate': interestRate
    }
    data = returnApiAsDict(payload)

    return data

@timer_dec
def BondRepaymentCalculator(purchasePrice : int, deposit : int, yearsToRepay : int, interestRate : float):
    '''Insert your property purchase price to calculate your total monthly bond repayments.'''

    # Valdidate Data
    if purchasePrice < 0:
        raise ValueError(f"Invalid purchasePrice '{purchasePrice}'. Must be greater than 0.")
    
    if deposit < 0:
        raise ValueError(f"Invalid deposit '{deposit}'. Must be greater than 0.")
    
    if yearsToRepay < 0 or yearsToRepay > 30 :
        raise ValueError(f"Invalid yearsToRepay '{yearsToRepay}'. Must be greater than 0 or less than 30.")
    
    if interestRate < 0:
        raise ValueError(f"Invalid interestRate '{interestRate}'. Must be greater than 0.")

    # contruct and send request
    payload = {
        'action': 'get_bond_repayment_calc_results',
        'purchasePrice': purchasePrice,
        'deposit': deposit,
        'yearsToRepay': yearsToRepay,
        'interestRate': interestRate
    }
    data = returnApiAsDict(payload)

    return data

@timer_dec
def TransferCostCalculator(purchasePrice : int, loanAmount : int, naturalOfStatus : str, sellerRegisteredForVAT : bool, statusOfPurchase : str):
    '''Calculate your bond registration and property transfer costs.'''

    # Validate data
    if purchasePrice < 0:
        raise ValueError(f"Invalid purchasePrice '{purchasePrice}'. Must be greater than 0.")
    
    if loanAmount < 0:
        raise ValueError(f"Invalid loanAmount '{loanAmount}'. Must be greater than 0.")
    
    if naturalOfStatus not in ["Sectional", "Freehold"]:
        raise ValueError(f"Invalid naturalOfStatus '{naturalOfStatus}'. Must be 'Sectional' or 'Freehold'.")
    
    if not isinstance(sellerRegisteredForVAT, bool):
        raise TypeError(f"Invalid sellerRegisteredForVAT '{sellerRegisteredForVAT}'. Must be a bool type.")
    
    if statusOfPurchase not in ["Natural Person", "Company", "Closed Corporation", "Trust"]:
        raise ValueError(f"Invalid statusOfPurchase '{statusOfPurchase}'. Must be 'Natural Person', 'Company', 'Closed Corporation' or 'Trust'.")
    
    # contruct and send request
    payload = {
        'action': 'get_transfer_costs_calc_results',
        'purchasePrice': purchasePrice,
        'loanAmount': loanAmount,
        'natureOfStatus': naturalOfStatus,
        'sellerRegisteredForVAT': sellerRegisteredForVAT,
        'statusOfPurchase' : statusOfPurchase
    }
    data = returnApiAsDict(payload)

    return data

@timer_dec
def ExtraPaymentsCalculator(currentBondDebt : int, monthlyRepayment : int, onceOffPayment : int, recurringOverpayment : int, remainingBondTerm : int, annualInterestRate : float):
    '''Calculate your savings on your total home loan cost by paying a little extra into your bond.'''

    # Validate Data
    if currentBondDebt < 0:
        raise ValueError(f"Invalid currentBondDebt '{currentBondDebt}'. Must be greater than 0.")
    
    if monthlyRepayment < 0:
        raise ValueError(f"Invalid monthlyRepayment '{monthlyRepayment}'. Must be greater than 0.")
    
    if onceOffPayment < 0:
        raise ValueError(f"Invalid onceOffPayment '{onceOffPayment}'. Must be greater than 0.")

    if recurringOverpayment < 0:
        raise ValueError(f"Invalid recurringOverpayment '{recurringOverpayment}'. Must be greater than 0.")

    if remainingBondTerm <= 0 or remainingBondTerm > 30:
        raise ValueError(f"Invalid remainingBondTerm '{remainingBondTerm}'. Must be beween or equal to 1 or 30.")
    
    if annualInterestRate < 0:
        raise ValueError(f"Invalid annualInterestRate '{annualInterestRate}'. Must be greater than 0.")

    # contruct and send request
    payload = {
        'action': 'get_extra_bond_payments_calc_results',
        'currentBondDebt': currentBondDebt,
        'monthlyRepayment': monthlyRepayment,
        'onceOffPayment': onceOffPayment,
        'recurringOverpayment': recurringOverpayment,
        'remainingBondTerm': remainingBondTerm,
        'annualInterestRate': annualInterestRate
    }
    data = returnApiAsDict(payload)


    return data

@timer_dec
def DepositSavingsCalculator(propertyValue: int, depositRequiredPercentage: float, currentSavings: int, dateDepositRequired: str, savingsInterestRate: float):
    '''Calculate how much you need to save and for how long, in order to pay a deposit on your dream home.'''

    # Validate data
    if propertyValue <= 0:
        raise ValueError(f"Invalid propertyValue '{propertyValue}'. Must be greater than 0.")

    if depositRequiredPercentage <= 0:
        raise ValueError(f"Invalid depositRequiredPercentage '{depositRequiredPercentage}'. Must be greater than 0.")

    if currentSavings < 0:
        raise ValueError(f"Invalid currentSavings '{currentSavings}'. Cannot be negative.")

    if savingsInterestRate <= 0:
        raise ValueError(f"Invalid savingsInterestRate '{savingsInterestRate}'. Must be greater than 0.")

    # Date format check
    # Date format check
    try:
        parsedDate = datetime.strptime(dateDepositRequired, "%Y-%m-%d")
        # Enforce zero-padded format by re-formatting and comparing
        if parsedDate.strftime("%Y-%m-%d") != dateDepositRequired:
            raise ValueError()
    except ValueError:
        raise ValueError(f"Invalid dateDepositRequired format '{dateDepositRequired}'. Must be in format YYYY-MM-DD e.g. '2026-05-28 or 2026-05-01'.")

    today = datetime.today()
    current_year = today.year
    current_month = today.month
    next_month = current_month + 1

    selected_year = parsedDate.year
    selected_month = parsedDate.month

    # Past years not allowed
    if selected_year < current_year:
        raise ValueError(f"Invalid dateDepositRequired '{dateDepositRequired}'. Year {selected_year} is in the past.")

    # Current year - only next month allowed
    if selected_year == current_year:
        if selected_month < next_month:
            raise ValueError(f"Invalid dateDepositRequired '{dateDepositRequired}'. Cannot select a date in the current or past month.")
        if selected_month > next_month:
            raise ValueError(f"Invalid dateDepositRequired '{dateDepositRequired}'. For {current_year} only next month {next_month:02d} is allowed.")

    # contruct and send request
    payload = {
        'action': 'get_home_loan_deposit_savings_calc_results',
        'propertyValue': propertyValue,
        'depositRequiredPercentage': depositRequiredPercentage,
        'currentSavings': currentSavings,
        'dateDepositRequired': dateDepositRequired,
        'savingsInterestRate': savingsInterestRate
    }
    data = returnApiAsDict(payload)

    return data

@timer_dec
def AmortisationCalculator(totalLoanAmount : int, interestRate : float, fixedInterestRate : float, totalMonthsOfLoan : int, totalMonthsOfFixedTerm : int):
    '''Calculate what percentage of your payment goes towards paying off your bond and what percentage goes towards interest.'''

    # Validate Valuse
    if totalLoanAmount < 0:
        raise ValueError(f"Invalid totalLoanAmount '{totalLoanAmount}. Must be greater than 0.'")
    
    if interestRate < 0:
        raise ValueError(f"Invalid interestRate '{interestRate}. Must be greater than 0.'")
    
    if fixedInterestRate < 0:
        raise ValueError(f"Invalid fixedInterestRate '{fixedInterestRate}. Must be greater than 0.'")
    
    if totalMonthsOfLoan < 0 or totalMonthsOfLoan > 999:
        raise ValueError(f"Invalid totalMonthsOfloan '{totalMonthsOfLoan}. Must be greater than 0 or less than 999'")
    
    if totalMonthsOfFixedTerm < 0 or totalMonthsOfFixedTerm > 24:
        raise ValueError(f"Invalid totalMonthsOfFixedTerm '{totalMonthsOfFixedTerm}. Must be greater than 0 or less than 24'")
    
    # contruct and send request
    payload = {
        'action': 'get_bond_amortisation_calc_results',
        'totalLoanAmount': totalLoanAmount,
        'interestRate': interestRate,
        'fixedInterestRate': fixedInterestRate,
        'totalMonthsOfLoan': totalMonthsOfLoan,
        'totalMonthsOfFixedTerm': totalMonthsOfFixedTerm
    }
    data = returnApiAsDict(payload)

    return data