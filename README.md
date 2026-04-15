# 📊 Amazon Product Analysis & Ranking System

This project focuses on analyzing Amazon product data and building ranking algorithms to identify the best products based on both quality and popularity.

---

## 🚀 Project Overview

The dataset contains information about 1000+ Amazon products, including:

* Product name and category
* Prices (actual & discounted)
* Ratings and number of reviews
* User reviews

The goal is to clean this real-world dataset and develop **ranking systems** to determine the most valuable products.

---

## 🧹 Data Cleaning

Real-world data is often messy. In this project:

* Currency symbols (₹) and commas were removed from price columns
* String values were converted into numerical types (`float64`)
* Invalid values in the `rating` column were handled using coercion
* Missing values in critical columns (`rating`, `rating_count`) were removed

---

## 📈 Ranking Algorithms

### 🔹 1. Log-Based Scoring

A custom scoring function was created:

```
score = rating × log(rating_count + 1)
```

**Purpose:**

* Balances rating and popularity
* Prevents extremely large vote counts from dominating

---

### 🔹 2. IMDb Weighted Rating

A more advanced and widely used formula:

```
WR = (v / (v + m)) × R + (m / (v + m)) × C
```

Where:

* **R** → product rating
* **v** → number of votes (rating_count)
* **C** → average rating across all products
* **m** → minimum votes threshold (set to 100)

**Purpose:**

* Penalizes products with very few ratings
* Produces more reliable and fair rankings

---

## 🔍 Key Insights

* Log-based scoring favors **popular products** with high engagement
* Weighted rating provides a more **balanced evaluation**
* Products with very high ratings but low vote counts are adjusted downward
* Reliable products tend to have both **high ratings and high review counts**

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib (optional for visualization)

---

## ▶️ How to Run

```bash
pip install pandas numpy matplotlib
python amazonsalerydata.py
```

---

## 📌 Example Output

### Top Products (Log Score)

* Highly popular products dominate rankings

### Top Products (Weighted Score)

* More balanced and trustworthy product rankings

---

## 💡 What I Learned

* Data cleaning is critical in real-world datasets
* Importance of handling missing and inconsistent data
* Difference between naive metrics and weighted scoring systems
* Building ranking algorithms using statistical reasoning

---

## 🚀 Future Improvements

* Add data visualizations (histograms, category analysis)
* Perform sentiment analysis on review texts
* Build an interactive dashboard
* Apply machine learning for product recommendation

---

## 📬 Conclusion

This project demonstrates how raw data can be transformed into meaningful insights and how different ranking strategies impact decision-making.

---
