"""Makes the practice data for the Data Analysis course (static/data/). The shop and its orders are invented."""
import csv, datetime, os, random
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'static', 'data')
os.makedirs(OUT, exist_ok=True)
R = random.Random(2026)
PRODUCTS = {'Exercise book': ('Stationery', 400, 260), 'Pen pack': ('Stationery', 1200, 750), 'Calculator': ('Electronics', 8500, 6100),
            'Backpack': ('Bags', 14500, 9800), 'Lunch box': ('Bags', 4200, 2900), 'Water bottle': ('Bags', 3500, 2100)}
WEIGHT = [30, 24, 9, 11, 12, 14]
QTY = {'Exercise book': (5, 24), 'Pen pack': (1, 8), 'Calculator': (1, 2), 'Backpack': (1, 2), 'Lunch box': (1, 3), 'Water bottle': (1, 4)}
def write(name, head, rows):
    with open(os.path.join(OUT, name), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
days = [datetime.date(2026, 1, 1) + datetime.timedelta(i) for i in range(181)]       # 1 Jan to 30 Jun
busy = [{1: 1.9, 2: 1.0, 3: .9, 4: 1.3, 5: 1.0, 6: .7}[d.month] * (1.5 if d.weekday() == 5 else .5 if d.weekday() == 6 else 1) for d in days]
rows = []
for d in sorted(R.choices(days, busy, k=300)):
    p = R.choices(list(PRODUCTS), WEIGHT)[0]
    rows.append([1001 + len(rows), d, R.choices(['Lagos', 'Abuja', 'Ibadan', 'Enugu'], [42, 26, 20, 12])[0], p, PRODUCTS[p][0],
                 R.randint(*QTY[p]), PRODUCTS[p][1], R.choices(['Transfer', 'Card', 'Cash'], [50, 32, 18])[0]])
write('shop_sales.csv', ['order_id', 'date', 'city', 'product', 'category', 'quantity', 'unit_price', 'payment'], rows)
write('products.csv', ['product', 'supplier', 'cost_price'],
      [[p, s, PRODUCTS[p][2]] for p, s in zip(list(PRODUCTS)[:5], ['PaperWorks', 'PaperWorks', 'TechSource', 'CarryCo', 'CarryCo'])]
      + [['Desk lamp', 'TechSource', 5200]])      # Water bottle is missing on purpose (joining lesson)
write('messy_orders.csv', ['order_id', 'date', 'city', 'product', 'quantity', 'unit_price'], [
    [1, '2026-03-02', 'Lagos', 'Backpack', 1, '14500'], [2, '2026-03-02', 'lagos ', 'Pen pack', 3, '1200'],
    [3, '2026-03-03', 'ABUJA', 'Calculator', '', '8500'], [4, '2026-03-04', 'Abuja', 'Lunch box', 2, '"4,200"'.strip('"')],
    [4, '2026-03-04', 'Abuja', 'Lunch box', 2, '4,200'], [5, 'not known', 'Ibadan', 'Pen pack', 2, '1200'],
    [6, '2026-03-06', '', 'Water bottle', 1, '3500'], [7, '2026-03-07', ' Enugu', 'Exercise book', 200, '400'],
    [8, '2026-03-07', 'Ibadan', 'Exercise book', 12, '400'], [9, '2026-03-08', 'Lagos', 'Backpack', 1, '14500']])
write('study.csv', ['student', 'hours', 'absences', 'score'], [[n, h, a, s] for n, h, a, s in zip(
    ['Ada', 'Bayo', 'Chika', 'Dayo', 'Efe', 'Femi', 'Grace', 'Hauwa', 'Ife', 'John', 'Kemi', 'Musa'],
    [2, 9, 5, 1, 7, 4, 10, 6, 3, 8, 5, 2], [6, 1, 3, 8, 2, 4, 0, 2, 5, 1, 2, 7], [48, 84, 66, 39, 70, 58, 91, 74, 50, 78, 61, 44])])
