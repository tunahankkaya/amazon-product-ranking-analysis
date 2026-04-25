# 📊 Amazon Product Analysis & Ranking Dashboard

This project analyzes Amazon product data and builds **data-driven ranking systems** to identify the most valuable products.
It also includes a **mini dashboard** to visually explore patterns in ratings, popularity, and categories.

---

## 🚀 Project Overview

The dataset contains information about 1000+ Amazon products, including:

* Product name and category
* Prices (actual & discounted)
* Ratings and number of reviews
* User-generated review data

The goal is to:

* Clean and preprocess real-world messy data
* Build ranking algorithms
* Extract insights through visualization

---

## 🧹 Data Cleaning

Real-world datasets require significant preprocessing:

* Removed currency symbols (₹) and formatting from price columns
* Converted string values to numeric types (`float64`)
* Handled invalid values in the `rating` column using coercion
* Removed rows with missing critical values (`rating`, `rating_count`)
* Cleaned `rating_count` column by removing commas

---

## 📈 Ranking Algorithms

### 🔹 1. Log-Based Scoring

```text
score = rating × log(rating_count + 1)
```

**Purpose:**

* Balances rating quality and popularity
* Prevents large vote counts from dominating

---

### 🔹 2. IMDb Weighted Rating

```text
WR = (v / (v + m)) × R + (m / (v + m)) × C
```

Where:

* **R** → product rating
* **v** → number of votes (rating_count)
* **C** → global average rating
* **m** → minimum vote threshold (100)

**Purpose:**

* Penalizes low-vote products
* Produces more reliable rankings

---

## 📊 Data Visualization Dashboard

A **mini dashboard** was built using Matplotlib to explore the dataset visually.

### 🔹 Included Visualizations:

1. **Rating Distribution (Histogram)**

   * Shows how ratings are distributed
   * Most products cluster between **4.0 – 4.5**

2. **Rating vs Rating Count (Scatter Plot)**

   * Reveals relationship between quality and popularity
   * High-rated products often have low vote counts
   * Popular products tend to have ratings between **3.5 – 4.5**

3. **Average Rating by Category (Bar Chart)**

   * Compares product quality across categories
   * Highlights differences between domains

---

## 🔍 Key Insights

* Most products are rated between **4.0 and 4.5**
* Perfect ratings (5.0) are rare among highly reviewed products
* Popularity does not always indicate quality
* High ratings with low votes are less reliable
* Reliable products balance **rating and rating_count**

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib

---

## ▶️ How to Run

```bash
pip install pandas numpy matplotlib
python analysis.py
python visualization.py
```

---

## 📸 Dashboard Preview

![](Figure_2.png)

---

## 💡 What I Learned

* Importance of data cleaning in real-world datasets
* How to design ranking algorithms using statistics
* Difference between naive and weighted scoring
* Extracting insights using data visualization
* Building a simple analytical dashboard

---

## 🚀 Future Improvements

* Interactive dashboard with Streamlit
* Sentiment analysis on review text
* Category-based ranking systems
* Machine learning-based recommendation system

---

## 📬 Conclusion

This project demonstrates how raw data can be transformed into meaningful insights using **data cleaning, statistical modeling, and visualization techniques**.

---
