# 📊 Netflix Titles Data Analysis

This project explores and analyzes the Netflix Titles dataset using Python, Pandas, Matplotlib, and Seaborn. The dataset provides information about the movies and TV shows available on Netflix, including type, cast, director, country, release year, rating, and more.

---

## 📁 Dataset

- **Source**: [Netflix Titles Dataset](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- **File**: `netflix_titles.csv`

---

## ⚙️ Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook / Python Script

---

## 🔍 Steps in the Analysis

### ✅ Data Cleaning
- Dropped duplicate records
- Converted `date_added` to datetime format
- Filled missing values in `country`, `director`, and `cast`

### 📊 Exploratory Data Analysis (EDA)

1. **Count of Movies vs TV Shows**  
   Bar chart showing the distribution of content types.

2. **Top 10 Countries Producing Netflix Content**  
   Horizontal bar chart of countries with the most titles.

3. **Year-wise Content Addition**  
   Line plot displaying the number of titles added each year.

4. **Top 10 Directors with Most Content**  
   Bar chart of directors with the highest number of titles.

5. **Most Common Ratings**  
   Bar chart showing most frequently used ratings (like TV-MA, PG-13, etc.).

6. **Top 10 Genres (Listed_in)**  
   Bar chart showing the most common genres on Netflix.

7. **Top 10 Most Frequent Cast Members**  
   Printed list of actors/actresses appearing most frequently (based on the cast column).

---

## 📈 Sample Visualizations

> All visualizations are generated using `matplotlib` and `seaborn`.

- 📉 Line plots for yearly trends  
- 📊 Bar plots for categories like type, genre, rating, and country  
- 👤 Frequency analysis for directors and cast members

---

## 📁 Folder Structure

netflix-analysis/
├── netflix_titles.csv
├── netflix_analysis.py # or .ipynb if you're using Jupyter
├── README.md



## 🚀 How to Run

1. Clone the repo:
   ```bash
   git clone https://github.com/yourusername/netflix-analysis.git
   cd netflix-analysis

2. Install dependencies:
   pip install pandas matplotlib seaborn

3. Run the script:
   python netflix_analysis.py



   🧑‍💻 Author
Name: Abhishek Kumar

GitHub: github.com/abhishek3723cu
