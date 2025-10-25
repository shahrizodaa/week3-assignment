print("===Museum Admission Calculator===")
print("Enter exhibit type: general,special, or vip")
print("Type 'done' when finished selecting exhibits\n")

general_price = 9.00
special_price = 14.00
vip_price = 20.00

total = 0.0

while True:
    exhibit = input("Enter exhibit type (general, special, vip or done): ").lower()
    if exhibit == "done":
        break
    elif exhibit == "general":
        total += general_price
        print(f"Price: {general_price:.2f} ")
    elif exhibit == "special":
        total += special_price
        print(f"Price: {special_price:.2f} ")
    elif exhibit == "vip":
        total += vip_price
        print(f"Price: {vip_price:.2f} ")
    else:
        print("Invalid type, please enter general, special, vip, or done.")
        continue      
    print(f"Current total: ${total:.2f} ")
    discount = 0.0
    if total >= 55.00:
       discount = 8.00

    final_total = total - discount

    print("\n=== Admission Summary ===")
    print(f"Subtotal: ${total:.2f} ")
    print(f"Group Visit Discount: -${discount:.2f} ")
    print(f"Final Total: ${final_total:.2f} ")
    print("Thank you for visiting! ")