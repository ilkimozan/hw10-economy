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

print("=== 4. THE SELL / BUY RULE ===")
both_count = 0
ratio_total = 0
ratios = {}
for item in items:
    if item[S] != "NA" and item[B] != "NA":
        sell = int(item[S])
        buy = int(item[B])
        if buy > 0:
            ratio = round(sell / buy, 2)
            both_count += 1
            ratio_total += sell / buy
            if ratio in ratios:
                ratios[ratio] += 1
            else:
                ratios[ratio] = 1

avg_ratio = ratio_total / both_count
top_ratio = 0
top_ratio_count = 0
for r in ratios:
    if ratios[r] > top_ratio_count:
        top_ratio = r
        top_ratio_count = ratios[r]

print(f"Items with both prices: {both_count:,}")
print(f"Most common sell/buy  : {top_ratio:.2f} ({top_ratio_count:,} items)")
print(f"Average sell/buy      : {avg_ratio:.2f}")
print()

print("=== 5. UNBUYABLE ITEMS (buy == NA) ===")
not_buyable = 0
unbuyable_cats = {}
for item in items:
    if item[B] == "NA":
        not_buyable += 1
        cat = item[C]
        if cat in unbuyable_cats:
            unbuyable_cats[cat] += 1
        else:
            unbuyable_cats[cat] = 1

print(f"Total unbuyable: {not_buyable:,} ({not_buyable / len(items) * 100:.1f}%)")
top(unbuyable_cats, 3)
print()

top_cat = ""
for cat in categories:
    if top_cat == "" or categories[cat] > categories[top_cat]:
        top_cat = cat

max_price, max_name = buy_list[0]

print("=" * 42)
print(f"{'ACNH ECONOMY REPORT':^42}")
print("=" * 42)
print(f"{'Total items':<22}{len(items):>20,}")
print(f"{'Categories':<22}{len(categories):>20,}")
print("-" * 42)
print(f"{'Largest category':<22}{top_cat:>20}")
print(f"{'Most expensive':<22}{max_name[:20]:>20}")
print(f"{'Highest buy price':<22}{max_price:>20,}")
print("-" * 42)
print(f"{'Best avg sell cat':<22}{best_cat:>20}")
print(f"{'Worst avg sell cat':<22}{worst_cat:>20}")
print(f"{'Most common ratio':<22}{top_ratio:>20.2f}")
print(f"{'Unbuyable items':<22}{not_buyable / len(items) * 100:>19.1f}%")
print("=" * 42)
