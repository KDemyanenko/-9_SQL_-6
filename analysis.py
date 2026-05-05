import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. Створення бази в пам'яті та наповнення даними
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE sales_data (
    month TEXT,
    revenue REAL
)
''')

data = [('Jan', 1200), ('Feb', 1500), ('Mar', 1100), ('Apr', 1800), ('May', 2100)]
cursor.executemany('INSERT INTO sales_data VALUES (?,?)', data)
conn.commit()

# 2. Читання з SQL за допомогою Pandas
query = "SELECT * FROM sales_data WHERE revenue > 1200"
df = pd.read_sql_query(query, conn)

print("Дані з бази:")
print(df)

# 3. Візуалізація
plt.figure(figsize=(10, 6))
plt.bar(df['month'], df['revenue'], color='skyblue')
plt.title('Аналіз доходів по місяцях (>1200)')
plt.xlabel('Місяць')
plt.ylabel('Дохід ($)')
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Збереження результату
plt.savefig('sales_chart.png')
print("\nГрафік збережено як 'sales_chart.png'")

# Закриття з'єднання
conn.close()