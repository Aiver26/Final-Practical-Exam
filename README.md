# CSU1162 Practical Examination — Question P5-Q27
**Student Name:** Patel Ayush Anil  
**Registration ID:** GF202572853  
**Group:** P5  

## 1. Problem Statement
**Book Trends Explorer (Open Library Search API):**  
Fetch book records for `"machine learning"` from the Open Library Search API (with `requests.exceptions.RequestException` fallback), clean missing `first_publish_year` entries using Pandas, group books by decade (`(year // 10) * 10`), find the top 5 authors using `explode()`, identify the book with the highest `edition_count`, and plot a bar chart of books published per decade.

## 2. Program Output (Fallback JSON)
```text
Rows dropped due to missing 'first_publish_year': 1

--- Top 5 Authors by Number of Books ---
author_name
Tom M. Mitchell          1
Christopher M. Bishop    1
Aurelien Geron           1
Ian Goodfellow           1
Yoshua Bengio            1
Name: count, dtype: int64

--- Book with Highest Edition Count ---
Title: Hands-On Machine Learning | Editions: 15

--- Books Published per Decade ---
decade
1990    1
2000    1
2010    2
dtype: int64
```

### Generated Chart
![Books per Decade](books_per_decade.png)

## 3. Follow-Up Questions (Part B)
* **B1:** 
  * **Decade with the most books:** 2010 (2 books)
  * **Book with highest `edition_count`:** Hands-On Machine Learning (15 editions)
  * **Rows dropped for missing years:** 1 row (*ML Notes*)
* **B2:** 
  * **`explode()`:** Converts each element of the list inside `author_name` into its own separate row while duplicating the rest of the book's data, enabling accurate per-author counting with `value_counts()` or `groupby()`.
  * **`//` operator:** Performs floor division (`2016 // 10 = 201`), and multiplying by `10` converts it to the decade (`201 * 10 = 2010`).
