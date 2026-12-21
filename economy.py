items = []
with open("acnh_items.csv", "r", encoding="utf-8") as f:
    for line in f:
        if line.strip():
            items.append(line.strip().split(","))

header = items.pop(0)

N = header.index("name")
C = header.index("category")
S = header.index("sell")
B = header.index("buy")


def top(counts, n):
    pairs = []
    for key in counts:
        pairs.append((counts[key], key))
    pairs.sort(reverse=True)
    for i in range(n):
        count, key = pairs[i]
        print(f"{i + 1}. {key:<25} {count:>6,}")


print("=== 1. TOP 5 CATEGORIES ===")
categories = {}
for item in items:
    cat = item[C]
    if cat in categories:
        categories[cat] += 1
    else:
        categories[cat] = 1

top(categories, 5)
print()

print("=== 2. TOP 5 MOST EXPENSIVE ITEMS ===")
buy_list = []
for item in items:
    if item[B] != "NA":
        buy_list.append((int(item[B]), item[N]))

buy_list.sort(reverse=True)
for i in range(5):
    price, name = buy_list[i]
    print(f"{i + 1}. {name:<35} {price:>10,}")
print()

print("=== 3. AVERAGE SELL PER CATEGORY ===")
sell_totals = {}
sell_counts = {}
for item in items:
    if item[S] != "NA":
        cat = item[C]
        price = int(item[S])
        if cat in sell_totals:
            sell_totals[cat] += price
            sell_counts[cat] += 1
        else:
            sell_totals[cat] = price
            sell_counts[cat] = 1

avg_list = []
for cat in sell_totals:
    avg = sell_totals[cat] / sell_counts[cat]
    avg_list.append((avg, cat))

avg_list.sort(reverse=True)
best_avg, best_cat = avg_list[0]
worst_avg, worst_cat = avg_list[-1]
print(f"Most valuable : {best_cat:<25} {best_avg:>10,.1f}")
print(f"Least valuable: {worst_cat:<25} {worst_avg:>10,.1f}")
print()


