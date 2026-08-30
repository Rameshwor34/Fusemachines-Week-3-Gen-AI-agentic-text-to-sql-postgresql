from agent import agent

dataset = [
    "List all products",
    "Get all customers",
    "Show all orders",
    "List all employees",
    "Get all offices",
    "Show product names and prices",
    "Get orders with customer names",
    "Count customers per country",
    "Total payments per customer",
    "Average product price",
    "Max payment amount"
]

results = []
success = 0

for q in dataset:

    decomposition = {
        "tables": ["products"],
        "columns": ["*"],
        "filters": [],
        "joins": []
    }

    output = agent(q, decomposition)

    if output["status"] == "success":
        success += 1

    results.append({
        "question": q,
        "sql": output["sql"],
        "status": output["status"],
        "summary": output.get("summary", "")
    })

for r in results:
    print(r)

print("\nAccuracy:", success / len(dataset))
