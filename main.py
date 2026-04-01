from utils.calculator_endpoints import *

def main():
    result = BondAffordabilityCalculator(500000, 42000, 15000, 20, 10.25)
    print("\n\nBondAffordabilityCalculator Funtion: " + str(result) +"\n\n")

    result = BondRepaymentCalculator(2500000, 1300000, 5, 10.6)
    print("BondRepaymentCalculator Funtion: " + str(result) +"\n\n")

    result = TransferCostCalculator(2000000, 1300000, 'Sectional', True, 'Natural Person')
    print("TransferCostCalculator Funtion: " + str(result) +"\n\n")

    result = ExtraPaymentsCalculator(300000, 14000, 50000, 1500, 30, 10.25)
    print("ExtraPaymentsCalculator Funtion: " + str(result) +"\n\n")

    result = DepositSavingsCalculator(1300000, 10, 250000, "2026-05-01", 7)
    print("DepositSavingsCalculator Funtion: " + str(result) +"\n\n")

    result = AmortisationCalculator(500000, 4.45, 7.8, 12, 12)
    print("AmortisationCalculator Funtion: " + str(result) +"\n\n")

if __name__ == "__main__":
    main()