import pandas as pd
import matplotlib.pyplot as plt

file = pd.read_csv('data/amazon.csv')

#data cleaning
file['rating'] = pd.to_numeric(file['rating'], errors='coerce')
file = file.dropna(subset=['rating', 'rating_count'])

if file['rating_count'].dtype == 'O':
    file['rating_count'] = file['rating_count'].str.replace(',', '').astype(float)

# 1 satır, 3 sütünluk bir yapı
fig, ax = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Amazon Product Analysis Dashboard', fontsize=16)


ax[0].set_title("Distribution of Product Ratings")
ax[0].hist(file['rating'])
ax[0].hist(file['rating'], bins=30, alpha=0.7)
ax[0].set_xlabel("Rating")
ax[0].set_ylabel("Number of Products")


ax[1].scatter(file['rating'],file['rating_count']) # x eksenine rating, y eksenine rating_count veriyoruz
ax[1].set_yscale('log') #rating_count çok büyük aralıkta
ax[1].set_title("Rating vs Rating Count")
ax[1].set_xlabel("Rating")
ax[1].set_ylabel("Rating Count (log scale)")


file['main_category'] = file['category'].str.split('|').str[0].sort_values(ascending=False)

category_mean = file.groupby('main_category')['rating'].mean()

ax[2].bar(category_mean.index, category_mean.values)
ax[2].tick_params(axis='x', rotation=45) # Eksen yazılarını döndürme
ax[2].set_title("Average Rating by Category")
ax[2].set_xlabel("Category")
ax[2].set_ylabel("Average Rating")

plt.show()

