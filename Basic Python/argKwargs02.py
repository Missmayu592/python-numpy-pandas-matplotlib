def createOrders(customer_names,*items,**details):
    print(f"Customer names:{customer_names} ")

# *args is received as a tuple
    print("Items: ", items)
    print("Order details:")
 # **kwargs is received as a dictionary 
    for key, value in details.items():
        print(f"  {key}: {value}")

createOrders("Sham","Coffee","Toast","Sandwitch","Macha", payment="UPI", city="Pune",tip=20)