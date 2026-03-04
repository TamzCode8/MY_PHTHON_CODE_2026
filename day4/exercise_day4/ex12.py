#
print("Welcome to Tamilore Discount Calculator")

#
purchase_amount = float(input("What is the purchase amount?:₦"))
subscription = input("What is the Subscription/ Membership (Gold,Silver,None?): ").lower()

if subscription == "gold":
    print(f"\nYou have a ----- SUPER-DISCOUNT ----- on the Purchase Amount ₦{purchase_amount}")
    print("Claim 50% Now by submitting The Receipt.")
elif subscription == "silver":
    print(f"\nYou have a ----- BIG-DISCOUNT ----- on the Purchase Amount ₦{purchase_amount}")
    print("Claim 25% Now by submitting The Receipt.")
elif subscription == "None":
    print(f"\nYou have a ----- Normal-DISCOUNT ----- on the Purchase Amount ₦{purchase_amount}")
    print("Claim 10% Now by submitting The Receipt.")
else:
    print("\n------------ 💰 NO DISCOUNT 💰  ------------")
    print("Please SUBSCRIBE Now or Become a MEMBER to Claim Massive DISCOUNT")