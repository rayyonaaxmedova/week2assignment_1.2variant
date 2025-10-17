dish1 = input("Enter the name of dish1: ")
price1 = float(input("Enter the price of dish1: "))
quantity1 = int(input("Enter the quantity of dish1: "))

dish2 = input("\n Enter the name of dish2: ")
price2 = float(input("Enter the price of dish2 :"))
quantity2 = int(input("Enter the quantity dish2: "))

dish3 = input("Enter the name of dish 3: ")
price3 = float(input("Enter the price of dish 3: "))
quantity3 = int(input("Enter the quantity dish 3: "))

order_time = int(input("Enter order time (hour in 24-hour format, e.g.,14 for 2 PM): "))
name = input("Enter your name: ")
student_id_input = input("Have you got a student ID? (yes/no): ")

subtotal_before_discounts = (price1 * quantity1)+(price2 * quantity2)+(price3 * quantity3)

student_rate = 0.15
student_discount_eligible = (student_id_input == 'yes')  #
student_discount_amount = subtotal_before_discounts * student_rate * student_discount_eligible


happy_hour_rate=0.2
happy_hour_eligible = (14 <= order_time <= 17)
happy_hour_amount = subtotal_before_discounts * happy_hour_rate * happy_hour_eligible

main_discount=student_discount_amount * (student_discount_amount>=happy_hour_amount) + happy_hour_amount * (happy_hour_amount>student_discount_amount)
is_student_applied=main_discount==student_discount_amount
large_order_eligible=subtotal_before_discounts>=150000
large_order_discount=subtotal_before_discounts * 0.05 * large_order_eligible

total_discount=(main_discount + large_order_discount)
subtotal_after_discount=subtotal_before_discounts - total_discount
service_charge =subtotal_after_discount* 0.10
subtotal_after_discount 


delivery_fee = (subtotal_before_discounts >= 100000) * 15000
free_delivery = subtotal_before_discounts < 100000

final_total = subtotal_after_discount+service_charge + delivery_fee 
total_saved = total_discount + (free_delivery * 15000)
print("==========Restaurant order system==========")
print("="*55)
print(f"Customer Name   : {name}")
print(f"Student Status  : {is_student_applied}")
print(f"Order Time(24h) : {order_time}")  


print("-"*55)
print(f"{'Dish':<15}{'Qty':<8}{'Price':<12}{'Total':<12}")
print("-"*55)
print(f"{dish1:<15}{quantity1:<8}{price1:<12.2f}{price1 * quantity1:<12.2f}")
print(f"{dish2:<15}{quantity2:<8}{price2:<12.2f}{price2 * quantity2:<12.2f}")
print(f"{dish3:<15}{quantity3:<8}{price3:<12.2f}{price3 * quantity3:<12.2f}")
print("-"*55)

print(f"Subtotal before discounts      : {subtotal_before_discounts:.2f}")
print(f"Student Discount (15%)         : {student_discount_amount:.2f} | Eligible: {student_discount_eligible}")
print(f"Eligible                       : {student_discount_eligible}")
print(f"Happy Hour Discount (20%)      : {happy_hour_amount:.2f} | Eligible: {happy_hour_eligible}")
print(f"Applied Main Discount          : {main_discount:.2f}")
print(f"Large Order Discount (5%)      : {large_order_discount:.2f} | Eligible: {large_order_eligible}")
print(f"Total Discounts                : {total_discount:.2f}")
print(f"Subtotal after Discounts       : {subtotal_after_discount:.2f}")
print(f"Service Charge (10%)           : {service_charge:.2f}")
print(f"Delivery Fee                   : {delivery_fee:.2f} | Free Delivery: {free_delivery}")
print("-"*55)
print(f"FINAL TOTAL                    : {final_total:.2f}")
print(f"TOTAL SAVED                    : {total_saved:.2f}")
print("="*55)