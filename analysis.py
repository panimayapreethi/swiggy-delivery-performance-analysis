import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Preethi123@",
    database="swiggy_analysis"
)

query = """
SELECT
    Road_traffic_density,
    ROUND(
        AVG(CAST(REPLACE(`Time_taken(min)`, '(min) ', '') AS UNSIGNED)),2
    ) AS Avg_Delivery_Time
FROM train
GROUP BY Road_traffic_density;
"""

df = pd.read_sql(query, conn)

print(df)
import matplotlib.pyplot as plt

city = ['Urban', 'Metropolitan', 'Semi-Urban']
avg_time = [23.09,27.37,49.71]

plt.figure(figsize=(8,5))
plt.bar(city, avg_time)

plt.title('Average Delivery Time by City')
plt.xlabel('City Category')
plt.ylabel('Average Delivery Time (Minutes)')

plt.tight_layout()
plt.savefig('city_analysis.png')
plt.show()