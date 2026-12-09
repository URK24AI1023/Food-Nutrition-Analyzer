# Food Nutrition Analyzer

## Project Overview

Food Nutrition Analyzer is a Python-based Data Science project developed to analyze the nutritional composition of different food items. It uses Machine Learning and data visualization techniques to classify foods into Healthy, Moderate, and High Calorie categories.

## Technologies Used

- Python
- Tkinter – Graphical User Interface
- Pandas – Data Manipulation
- NumPy – Numerical Computation
- Matplotlib – Data Visualization
- Scikit-learn – Machine Learning
- Pillow – Image Processing

## Machine Learning Algorithm

**K-Means Clustering (Unsupervised Learning)**

The algorithm groups food items into three clusters based on their nutritional attributes, including calories, protein, fat, carbohydrates, fiber, sugars, and sodium.

## Features

- Upload nutritional datasets in CSV and Excel formats.
- Automatic data cleaning and preprocessing.
- Missing value handling using mean imputation.
- Feature standardization using StandardScaler.
- Food classification into three nutritional categories.
- Graphical visualization of nutritional clusters.
- Search for individual food items.
- Suggestions for lower-calorie alternatives within the same category.

## Project Workflow

1. Upload the food nutrition dataset.
2. Clean and preprocess the nutritional data.
3. Standardize numerical features.
4. Apply K-Means clustering.
5. Categorize food items based on average calorie levels.
6. Visualize clusters using a scatter plot.
7. Search for food items and display lower-calorie alternatives.

## Screenshots

### File Upload

![File Upload](screenshots/file_upload.png)

### Main Interface

![Main Interface](screenshots/main_interface.png)

### Nutrition Cluster Visualization

![Cluster Visualization](screenshots/cluster_visualization.png)

### Food Analysis

![Food Analysis](screenshots/food_analysis.png)

## How to Run the Project

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python food_nutrition_analyzer.py
```

## Conclusion

The Food Nutrition Analyzer demonstrates the practical application of Data Science, Machine Learning, and Data Visualization in the field of food and nutrition. It transforms nutritional datasets into meaningful insights and helps users compare food items more easily.