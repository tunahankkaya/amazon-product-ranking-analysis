import pandas as pd
import matplotlib.pylab as plt
import seaborn as sns

file = pd.read_csv('data/amazon.csv')

file['rating'] = pd.to_numeric(file['rating'], errors='coerce')


file['rating_count'] = (
    file['rating_count']
    .astype(str)
    .str.replace(',', '')
)
file['rating_count'] = pd.to_numeric(file['rating_count'],errors='coerce')


price_columns = ['actual_price', 'discounted_price']

for col in price_columns:
    file[col] = (
        file[col]
        .astype(str)
        .str.replace('₹', '', regex=False)
        .str.replace(',', '', regex=False)
        .str.strip()
    )

    file['discounted_price'] = (
    file['discounted_price']
    .astype(str)
    .str.replace(r'[^0-9.]', '', regex=True)
)

file['discounted_price'] = pd.to_numeric(
    file['discounted_price'],
    errors='coerce'
)

file[col] = pd.to_numeric(file[col], errors='coerce')
file['discount_percentage'] = pd.to_numeric(
file['discount_percentage'],
    errors='coerce')

file['actual_price'] = pd.to_numeric(
file['actual_price'],
    errors='coerce')

file['saved_amount'] = (file['actual_price'] - file['discounted_price'])

#yüksek indirim gerçekten rating artırıyor mu?
#yüksek indirim daha fazla yorum getiriyor mu?
#pahalı ürünlerde indirim oranı gerçekten daha mı yüksek?


numeric_columns = [
        'rating',
        'rating_count',
        'actual_price',
        'discounted_price',
        'saved_amount',
        'discount_percentage'
    ]

corr_matrix = file[numeric_columns].corr()
print(corr_matrix)

plt.figure(figsize=(10, 7))

sns.heatmap(
    corr_matrix,
    annot=True,
    cmap="coolwarm",
      fmt='.2f',
    linewidths=0.5
)
plt.title('Correlation Heatmap')
plt.show()


