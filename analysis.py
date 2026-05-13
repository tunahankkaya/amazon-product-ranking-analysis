import pandas as pd
import numpy as np

file = pd.read_csv("data/amazon.csv")
# Clean the discounted_price column by removing currency symbol and thousands separators

cleanedDiscountedPrices = file['discounted_price'].str.replace('₹','').str.replace(',','').astype(float)
file['discounted_price'] = cleanedDiscountedPrices

cleanedActualPrices = file['actual_price'].str.replace('₹','').str.replace(',','').astype(float)
file['actual_price'] = cleanedActualPrices

cleanedRatingCount = file['rating_count'].str.replace(',','').astype(float)
file['rating_count'] = cleanedRatingCount

# Remove rows with missing values in rating_count column to prevent errors
file = file.dropna(subset=['rating_count'])

# Convert rating column to numeric format, replacing invalid values with NaN
parsingRatings = pd.to_numeric(file['rating'],errors='coerce')
file['rating'] = parsingRatings

# Remove rows where rating column contains NaN values
file = file.dropna(subset=['rating'])

# Calculate score using rating multiplied by logarithm of rating count
file['score'] = file['rating']*np.log(file['rating_count']+1)
print(file[['product_id','product_name','category','score']].sort_values(by='score',ascending=False).head(10))

# Calculate weighted ratings using IMDb WEIGHTED RATING method
C = file['rating'].mean()  # Mean of all ratings across the dataset
m = 100  # Minimum vote threshold
R = file['rating']
v = file['rating_count']
file['weighted_score'] = (v / (v + m)) * R  +  (m / (v + m)) * C  # Weighted rating formula
print(file[['product_id','product_name','category','weighted_score']].sort_values(by='weighted_score',ascending=False).head(10))

