#student name：Yuchen Song
import random

def display_products(temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6):
    """Display product menu"""
    # Use tuple to store product names (immutable)
    product_names = ("coca-cola", "pepsi", "fanta", "americano", "latte", "spring water")

    # Use tuple to store prices (immutable)
    prices = (2.5, 2.5, 2.5, 2.0, 3.0, 1.0)  # Index 0: coca-cola, 1: pepsi, ..., 5: spring water

    # Display product menu
    print("1.", product_names[0], "quantity:", temp_quantity1, " $", prices[0], end="\t")  # Product 1
    print("2.", product_names[1], "quantity:", temp_quantity2, " $", prices[1], end="\n")  # Product 2
    print("3.", product_names[2], "quantity:", temp_quantity3, " $", prices[2], end="\t\t\t")  # Product 3
    print("4.", product_names[3], "quantity:", temp_quantity4, " $", prices[3], end="\n")  # Product 4
    print("5.", product_names[4], "quantity:", temp_quantity5, " $", prices[4], end="\t\t")  # Product 5
    print("6.", product_names[5], "quantity:", temp_quantity6, " $", prices[5], end="\n")  # Product 6


def shopping_management(temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6, need_pay):
    """Shopping management"""
    # Use list to store temporary quantities
    temp_quantities = [temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6]

    choice1 = input("Please enter your choice (1-6): ")  # Get user input

    # Input validation
    if choice1 == "1":
        idx = 0
        product_num = 1
    elif choice1 == "2":
        idx = 1
        product_num = 2
    elif choice1 == "3":
        idx = 2
        product_num = 3
    elif choice1 == "4":
        idx = 3
        product_num = 4
    elif choice1 == "5":
        idx = 4
        product_num = 5
    elif choice1 == "6":
        idx = 5
        product_num = 6
    else:
        print("Invalid choice, please try again")
        return temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6, need_pay

    # Display product info based on choice
    if product_num == 1:
        print("1. coca-cola quantity:", temp_quantities[0], " $2.5")
    elif product_num == 2:
        print("2. pepsi quantity:", temp_quantities[1], " $2.5")
    elif product_num == 3:
        print("3. fanta quantity:", temp_quantities[2], " $2.5")
    elif product_num == 4:
        print("4. americano quantity:", temp_quantities[3], " $2.0")
    elif product_num == 5:
        print("5. latte quantity:", temp_quantities[4], " $3.0")
    elif product_num == 6:
        print("6. spring water quantity:", temp_quantities[5], " $1.0")

    # Handle purchase quantity
    num = int(input("Please enter purchase quantity: "))
    if num <= temp_quantities[idx]:
        # Calculate total price
        if product_num <= 3:
            price = 2.5
        elif product_num == 4:
            price = 2.0
        elif product_num == 5:
            price = 3.0
        else:
            price = 1.0

        total_price = num * price
        need_pay += total_price
        # Update corresponding temporary quantity variable
        if product_num == 1:
            temp_quantity1 -= num
        elif product_num == 2:
            temp_quantity2 -= num
        elif product_num == 3:
            temp_quantity3 -= num
        elif product_num == 4:
            temp_quantity4 -= num
        elif product_num == 5:
            temp_quantity5 -= num
        elif product_num == 6:
            temp_quantity6 -= num
        print("Total price: $", f"{total_price:.2f}")
    else:
        print("Insufficient stock, please choose again")

    return temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6, need_pay

def process_cash_payment(need_pay, temp_quantities, quantities):
    """cash"""
    cash = float(input("Please enter cash amount: $"))
    if cash < need_pay:
        print("Transaction failed, insufficient amount")
        # Restore stock
        return [quantities[i] for i in range(6)], False
    else:
        change = cash - need_pay
        print("Change: $", f"{change:.2f}", "Please take your change")
        return temp_quantities, True

def process_credit_card_payment(temp_quantities):
    """credit-card"""
    print("Please insert your credit card")
    password = input("Please enter password: ")
    print("Payment successful")
    return temp_quantities, True

def process_mobile_payment(temp_quantities):
    """mobile payment"""
    print("Please scan QR code")
    password = input("Please enter password: ")
    print("Payment successful")
    return temp_quantities, True

def process_lucky_discount(need_pay, temp_quantities, quantities):
    """lucky discount"""
    print("Drawing lucky discount...")
    result = random.choice(["1", "2", "2", "2", "2", "2", "2", "2", "2", "3"])  # 10% chance discount, 10% chance free
    discounts = {"1": 0.9, "2": 1.0, "3": 0.0}

    if result == "1":  # 10% discount
        final_price = round(need_pay * discounts[result], 2)
        print(f"Congratulations! You got 10% discount! New price: ${final_price:.2f}")
        return final_price, temp_quantities, False
    elif result == "3":  # Free
        print("Congratulations! You got free purchase!")
        return 0, quantities, True
    else:
        print("Sorry, no discount this time")
        return need_pay, temp_quantities, False

def payment_management(temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6,
                       quantity1, quantity2, quantity3, quantity4, quantity5, quantity6, need_pay):
    """Payment management (includes lucky draw feature)"""
    # Use list to store payment methods
    payment_methods = ["Cash", "Credit Card", "Mobile Payment", "Lucky Discount", "Cancel"]
    temp_quantities = [temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6]
    quantities = [quantity1, quantity2, quantity3, quantity4, quantity5, quantity6]

    print("Amount to pay: $", f"{need_pay:.2f}")
    print("Processing payment...")
    # Display payment options
    for i in range(len(payment_methods)):
        method = payment_methods[i]
        print(f"{i + 1}. {method}", end=" " if i < len(payment_methods) - 1 else "\n")

    choice2 = input("Please select payment method (1-5): ")

    payment_success = False
    if choice2 == "1":  # Cash payment
        new_quantities, payment_success = process_cash_payment(need_pay, temp_quantities, quantities)
    elif choice2 == "2":  # Credit card payment
        new_quantities, payment_success = process_credit_card_payment(temp_quantities)
    elif choice2 == "3":  # Mobile payment
        new_quantities, payment_success = process_mobile_payment(temp_quantities)
    elif choice2 == "4":  # Lucky discount
        need_pay, new_quantities, payment_success = process_lucky_discount(need_pay, temp_quantities, quantities)
        if not payment_success and need_pay > 0:
            print("Please select payment method for discounted price:")
            print("1. Cash 2. Credit Card 3. Mobile Payment 4. Cancel")
            choice2 = input("Please select payment method (1-4): ")
            if choice2 == "1":
                new_quantities, payment_success = process_cash_payment(need_pay, new_quantities, quantities)
            elif choice2 == "2":
                new_quantities, payment_success = process_credit_card_payment(new_quantities)
            elif choice2 == "3":
                new_quantities, payment_success = process_mobile_payment(new_quantities)
            elif choice2 == "4":
                print("Transaction cancelled")
                new_quantities = quantities
            else:
                print("Invalid payment method, transaction failed")
                new_quantities = quantities
    elif choice2 == "5":  # Cancel transaction
        print("Transaction cancelled")
        new_quantities = quantities
    else:
        print("Invalid payment method, transaction failed")
        new_quantities = quantities

    if payment_success:
        quantities = new_quantities
    else:
        temp_quantities = new_quantities

    return (*quantities, *temp_quantities, need_pay)

def main():
    """Main function"""
    # Initialize product information
    print("\n\n ******** Beverage Vending Machine ********\n")
    keep_going = input("Welcome to the vending machine, would you like to purchase? (y continue/q quit): ")
    need_pay = 0

    # Initialize product data
    quantity1 = 10
    quantity2 = 8
    quantity3 = 6
    quantity4 = 10
    quantity5 = 10
    quantity6 = 20

    # Initialize temporary quantities
    temp_quantity1 = quantity1
    temp_quantity2 = quantity2
    temp_quantity3 = quantity3
    temp_quantity4 = quantity4
    temp_quantity5 = quantity5
    temp_quantity6 = quantity6

    # Main loop
    while keep_going == "y":
        display_products(temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6)  # Display product menu
        temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6, need_pay = shopping_management(
            temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6, need_pay
        )
        keep_going = input("Continue shopping? (y continue/q quit): ")

    # Exit handling
    if keep_going == "q":
        if need_pay > 0:
            quantity1, quantity2, quantity3, quantity4, quantity5, quantity6, temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6, need_pay =\
                payment_management(temp_quantity1, temp_quantity2, temp_quantity3, temp_quantity4, temp_quantity5, temp_quantity6,quantity1, quantity2, quantity3, quantity4, quantity5, quantity6, need_pay)
        else:
            print("No items purchased, thank you for using the vending machine!")

    # Display final stock
    print("\nRemaining stock:")
    display_products(quantity1, quantity2, quantity3, quantity4, quantity5, quantity6)

# Start vending machine
if __name__ == "__main__":
    main()