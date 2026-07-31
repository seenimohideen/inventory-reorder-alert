import csv

restockitems = []
with open("stock.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if int(row["current_quantity"]) <= int(row["reorder_threshold"]):
            restockitems.append(row)




for item in restockitems:
    print(
        f"{item['item_name']}  Current: {item['current_quantity']} Threshold: {item['reorder_threshold']}"
    )

# Save report create a=new file
with open("restock_report.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Item Name", "Current Quantity", "Reorder Threshold"])

    for item in restockitems:
        writer.writerow([
            item["item_name"],
            item["current_quantity"],
            item["reorder_threshold"]
        ])

print("Report saved as restock_report.csv")