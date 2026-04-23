import json

# LOAD DATA
def load_file():
    with open("C:/Users/Liam/Desktop/New folder (2)/database.json", "r") as file:
        return json.load(file)
   

# SAVE DATA
def save_file(data):
    with open("database.json", "w") as file:
        json.dump(data, file, indent=4)

def create_sale():
    data = load_file()

    new_sale = {
        "sale_id": len(data["sales"]) + 1,
        "student_id": int(input("Enter student_id: ")),
        "snack_id": int(input("Enter snack_id: ")),
        "quantity": int(input("Enter quantity: ")),
        "total_price": int(input("Enter total price: ")),
        "date": input("Enter date (YYYY-MM-DD): "),
        "day": input("Enter day: ")
    }

    data["sales"].append(new_sale)
    save_file(data)
    print("Sale added!")

def read_sales():
    data = load_file()

    print("\n--- SALES LIST ---")
    for sale in data["sales"]:
        print(sale)

def update_sale():
    data = load_file()
    sale_id = int(input("Enter sale_id to update: "))

    for sale in data["sales"]:
        if sale["sale_id"] == sale_id:
            sale["quantity"] = int(input("New quantity: "))
            sale["total_price"] = int(input("New total price: "))
            print("Sale updated")
            break

    save_file(data)

def delete_sale():
    data = load_file()
    sale_id = int(input("Enter sale_id to delete: "))

    data["sales"] = [s for s in data["sales"] if s["sale_id"] != sale_id]

    save_file(data)
    print("Sale deleted")

# ---------------- REPORTS ---------------- #

# total Revenue
def total_revenue():
    data = load_file()
    total = sum(s["total_price"] for s in data["sales"])
    print("Total Revenue:", total)

# Most Popular Snack
def most_popular_snack():
    data = load_file()
    counts = {}

    for sale in data["sales"]:
        snack = sale["snack_id"]
        counts[snack] = counts.get(snack, 0) + sale["quantity"]

    max_snack = max(counts, key=counts.get)

    for s in data["snacks"]:
        if s["snack_id"] == max_snack:
            print("Most Popular Snack:", s["name"], "-", counts[max_snack])

# sales Per Day
def sales_per_day():
    data = load_file()
    counts = {}

    for sale in data["sales"]:
        day = sale["day"]
        counts[day] = counts.get(day, 0) + 1

    print("Sales per day:", counts)

# top Buyer
def top_buyer():
    data = load_file()
    spending = {}

    for sale in data["sales"]:
        sid = sale["student_id"]
        spending[sid] = spending.get(sid, 0) + sale["total_price"]

    top = max(spending, key=spending.get)

    for student in data["students"]:
        if student["student_id"] == top:
            print("Top Buyer:", student["name"], "-", spending[top])

# Average money spent
def average_spending():
    data = load_file()
    total = sum(s["total_price"] for s in data["sales"])
    avg = total / len(data["sales"])
    print("Average Spending:", round(avg, 2))

# Trends
def trends():
    print("Trends:")
    print("- Chips are the most popular snacks")
    print("- Sales are evenly spread across days")
    print("- Some students spend more than others")

#run progarm

if __name__ == "__main__":
    print("Running Reports...\n")

    total_revenue()
    most_popular_snack()
    sales_per_day()
    top_buyer()
    average_spending()
    trends()

