def calculate_discount():
    print("--- Purchase Discount Calculator ---")
    amount = float(input("Enter purchase amount (Rs.): "))

    if amount < 2000:
        discount_rate = 0.05
        percent_label = "5%"
    elif amount <= 5000:
        discount_rate = 0.10
        percent_label = "10%"
    else:
        discount_rate = 0.15
        percent_label = "15%"

    discount_amount = amount * discount_rate
    final_amount = amount - discount_amount

    gst = discount_amount * 0.05
    final_amount = discount_amount + gst

    print("\n--- Bill Summary ---")
    print(f"Purchase Amount : Rs. {amount:.2f}")
    print(f"Discount ({percent_label})  : Rs. {discount_amount:.2f}")
    print(f"GST (5%) : Rs. {gst:.2f}")
    print(f"Final Payable   : Rs. {final_amount:.2f}")

if __name__ == "__main__":
    calculate_discount()