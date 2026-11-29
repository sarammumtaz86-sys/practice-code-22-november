def make_invoice(client, amount, tax=20):
    total = amount + (amount * tax)
    return f"Invoice for {client}: Rs {total:,.0f}" # ,.0f for  50,000 

print(make_invoice("John Doe", 1000))
print(make_invoice("Jane Smith", 2000, tax=0))
print(make_invoice("Alice Johnson", 1500, tax=0.10))