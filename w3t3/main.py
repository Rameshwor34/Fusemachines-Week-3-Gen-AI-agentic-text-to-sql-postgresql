from pipeline import run

question = "Show all orders placed by customers in Germany"

# STEP 2: Structured decomposition (Task 2 output)
decomposition = {
    "intent": "Retrieve orders",
    "tables": ["orders", "customers"],
    "columns": ["orderNumber", "customerName"],
    "filters": ["country = 'Germany'"],
    "joins": [
        {
            "table": "customers c",
            "on": "orders.customerNumber = c.customerNumber"
        }
    ]
}

result = run(question, decomposition)

print(result)