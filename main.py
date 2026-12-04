def read_number(message, allow_zero):

    while True:
        try:
            number = float(input(message))

            if number < 0:
                print("❌ Please enter a number that is 0 or more.")
            elif number == 0 and not allow_zero:
                print("❌ Daily usage must be greater than 0.")
            else:
                return number
        except ValueError:
            print("❌ That was not a number. Please try again.")


def show_report(ingredients, stock, daily_usage):

    urgent_count = 0
    soon_count = 0
    enough_count = 0

    print("\n========= 📊 CAFE INVENTORY REPORT =========")

    for ingredient in ingredients:
        days_left = round(stock[ingredient] / daily_usage[ingredient], 1)
        target_stock = daily_usage[ingredient] * 3
        order_amount = target_stock - stock[ingredient]

        if order_amount < 0:
            order_amount = 0

        if days_left <= 1:
            status = "🚨 URGENT"
            reason = "Stock may run out within one day."
            urgent_count += 1
        elif days_left <= 3:
            status = "⚠️ REORDER SOON"
            reason = "Stock may run out within three days."
            soon_count += 1
        else:
            status = "✅ ENOUGH STOCK"
            reason = "Current stock should last more than three days."
            enough_count += 1

        print(f"""Ingredient: {ingredient}
Current stock: {round(stock[ingredient], 2)}
Average daily use: {round(daily_usage[ingredient], 2)}
Estimated days left: {days_left}
Status: {status}
Suggested order quantity: {round(order_amount, 2)}
Reason: {reason}
============================================""")

    print(f"""
================ 📋 SUMMARY ================
🚨 Urgent items: {urgent_count}
⚠️ Items to reorder soon: {soon_count}
✅ Items with enough stock: {enough_count}
============================================""")


def main():
    ingredients = [
        "☕ Coffee beans (kg)",
        "🥛 Milk (litres)",
        "🍬 Sugar (kg)",
        "🫖 Tea (kg)",
        "🍫 Cocoa powder (kg)",
        "🍦 Cream (litres)",
        "💧 Water (litres)",
        "🥤 Paper cups (pieces)",
        "⭕ Cup lids (pieces)",
        "🧃 Juice (litres)",
    ]

    stock = {}
    daily_usage = {}

    print("""============================================
☕ Cafe Inventory Assistant
📝 Enter stock and average daily use for each ingredient.
⚖️ Use the same unit for stock and daily use.
============================================""")

    for ingredient in ingredients:
        print(f"\n{ingredient}")
        stock[ingredient] = read_number("📦 Current stock: ", True)
        daily_usage[ingredient] = read_number("📉 Average daily use: ", False)

    show_report(ingredients, stock, daily_usage)


main()
