
# MENU-DRIVEN SHOPPING SUPPORT CHATBOT

def main_menu():
    print("\n===================================")
    print("       SHOPPING SUPPORT BOT")
    print("===================================")
    print("Hello! Welcome to Shopping Support.")
    print("How can I help you today?\n")

    print("1. My Orders")
    print("2. Cancel Order")
    print("3. Return / Replace Product")
    print("4. Refund Status")
    print("5. Payment Issues")
    print("6. Delivery Issues")
    print("7. Account Related Issues")
    print("8. Talk to Customer Support")
    print("9. Exit")

    choice = input("\nEnter your choice: ")
    return choice


def my_orders():
    print("\n--- MY ORDERS ---")
    print("1. View Recent Orders")
    print("2. Track My Order")
    print("3. Order Not Received")
    print("4. Wrong Product Received")
    print("5. Back to Main Menu")

    choice = input("\nSelect an option: ")

    if choice == "1":
        print("\nBot: Here are your recent orders.")
        print("1. Mobile Phone - Delivered")
        print("2. Headphones - Shipped")

    elif choice == "2":
        order_id = input("\nEnter your Order ID: ")
        print("Bot: Checking order", order_id)
        print("Bot: Your order is currently in transit.")

    elif choice == "3":
        print("\nBot: Sorry for the inconvenience.")
        print("1. Order shows delivered")
        print("2. Order is delayed")

        sub = input("Select your issue: ")

        if sub == "1":
            print("Bot: Please check with your security or neighbours.")
        elif sub == "2":
            print("Bot: Your order may be delayed. Please check tracking details.")

    elif choice == "4":
        print("Bot: We are sorry you received the wrong product.")
        print("Please choose Return / Replace Product from the main menu.")

    elif choice == "5":
        return

    else:
        print("Invalid choice!")


def cancel_order():
    print("\n--- CANCEL ORDER ---")
    order_id = input("Enter your Order ID: ")

    print("\nWhy do you want to cancel?")
    print("1. Ordered by mistake")
    print("2. Found a better price")
    print("3. Delivery taking too long")
    print("4. Other reason")

    reason = input("\nSelect reason: ")

    if reason in ["1", "2", "3", "4"]:
        print("\nBot: Your cancellation request has been noted.")
        print("Bot: Order ID:", order_id)
        print("Bot: Please confirm cancellation.")
        print("1. Confirm")
        print("2. Go Back")

        confirm = input("Enter choice: ")

        if confirm == "1":
            print("Bot: Cancellation request submitted successfully.")
        else:
            print("Bot: Cancellation request not submitted.")
    else:
        print("Invalid choice!")


def return_product():
    print("\n--- RETURN / REPLACE PRODUCT ---")
    print("1. Return a Product")
    print("2. Replace a Product")
    print("3. Damaged Product")
    print("4. Missing Product")
    print("5. Back to Main Menu")

    choice = input("\nSelect an option: ")

    if choice in ["1", "2", "3", "4"]:
        order_id = input("Enter your Order ID: ")

        if choice == "1":
            print("Why do you want to return the product?")
            print("1. Product not as expected")
            print("2. Size / Fit issue")
            print("3. Other reason")

        elif choice == "2":
            print("Why do you want a replacement?")
            print("1. Size issue")
            print("2. Defective product")
            print("3. Wrong product")

        elif choice == "3":
            print("Please select the damage type:")
            print("1. Physically damaged")
            print("2. Not working")
            print("3. Missing parts")

        else:
            print("Please select:")
            print("1. Missing accessory")
            print("2. Missing item")

        reason = input("Enter your choice: ")

        print("\nBot: Your request details have been recorded.")
        print("Bot: Order ID:", order_id)
        print("Bot: Our support team will review your request.")

    elif choice == "5":
        return
    else:
        print("Invalid choice!")


def refund_status():
    print("\n--- REFUND STATUS ---")
    print("1. Refund Not Received")
    print("2. Refund Processing")
    print("3. Refund Credited to Wrong Account")

    choice = input("\nSelect an option: ")

    if choice in ["1", "2", "3"]:
        order_id = input("Enter your Order ID: ")
        print("\nBot: Checking refund details for", order_id)

        if choice == "1":
            print("Bot: Please check your original payment method.")
        elif choice == "2":
            print("Bot: Your refund status needs to be verified.")
        else:
            print("Bot: Please contact payment support for assistance.")

    else:
        print("Invalid choice!")


def payment_issues():
    print("\n--- PAYMENT ISSUES ---")
    print("1. Payment Failed")
    print("2. Money Deducted but Order Not Placed")
    print("3. Payment Pending")
    print("4. Unable to Apply Coupon")

    choice = input("\nSelect an option: ")

    if choice in ["1", "2", "3", "4"]:
        if choice == "1":
            print("Bot: Please try another payment method.")
        elif choice == "2":
            print("Bot: Please enter your transaction ID.")
            transaction = input("Transaction ID: ")
            print("Bot: Transaction recorded:", transaction)
        elif choice == "3":
            print("Bot: Please wait for payment confirmation.")
        else:
            print("Bot: Please check coupon validity and terms.")

    else:
        print("Invalid choice!")


def delivery_issues():
    print("\n--- DELIVERY ISSUES ---")
    print("1. Delivery Delayed")
    print("2. Delivery Address Change")
    print("3. Delivery Agent Not Contacting")
    print("4. Order Marked Delivered but Not Received")

    choice = input("\nSelect an option: ")

    if choice in ["1", "2", "3", "4"]:
        order_id = input("Enter your Order ID: ")

        print("\nBot: We have received your delivery query.")
        print("Bot: Order ID:", order_id)

        if choice == "1":
            print("Bot: Please check your latest tracking details.")
        elif choice == "2":
            print("Bot: Address changes depend on the order's shipping status.")
        elif choice == "3":
            print("Bot: We recommend checking the delivery updates.")
        else:
            print("Bot: Please check with your security or neighbours.")

    else:
        print("Invalid choice!")


def account_issues():
    print("\n--- ACCOUNT RELATED ISSUES ---")
    print("1. Forgot Password")
    print("2. Unable to Login")
    print("3. Update Mobile Number")
    print("4. Account Blocked")

    choice = input("\nSelect an option: ")

    if choice == "1":
        print("Bot: Use Forgot Password to reset your password.")
    elif choice == "2":
        print("Bot: Please check your login credentials.")
    elif choice == "3":
        print("Bot: Go to Profile Settings to update your number.")
    elif choice == "4":
        print("Bot: Please contact customer support.")
    else:
        print("Invalid choice!")


def customer_support():
    print("\n--- CUSTOMER SUPPORT ---")
    print("1. Raise a Complaint")
    print("2. Request a Callback")
    print("3. Back to Main Menu")

    choice = input("\nSelect an option: ")

    if choice == "1":
        issue = input("Please describe your issue: ")
        print("Bot: Your complaint has been recorded.")
        print("Issue:", issue)

    elif choice == "2":
        phone = input("Enter your contact number: ")
        print("Bot: Callback request noted for:", phone)

    elif choice == "3":
        return

    else:
        print("Invalid choice!")


# MAIN PROGRAM

while True:

    choice = main_menu()

    if choice == "1":
        my_orders()

    elif choice == "2":
        cancel_order()

    elif choice == "3":
        return_product()

    elif choice == "4":
        refund_status()

    elif choice == "5":
        payment_issues()

    elif choice == "6":
        delivery_issues()

    elif choice == "7":
        account_issues()

    elif choice == "8":
        customer_support()

    elif choice == "9":
        print("\nBot: Thank you for contacting us!")
        print("Have a great day!")
        break

    else:
        print("\nBot: Invalid selection. Please try again.")

