import os

dirs = [d for d in os.listdir('.') if os.path.isdir(d) and not d.startswith('.') and d != 'assets']

categories = {
    "Healthcare & Medical": [
        "Alzheimer Detection", "Breast Cancer Wisconsin", "Diabetes Prediction",
        "Heart Failure Prediction", "Parkinsons Disease Detection", "Stroke Prediction",
        "Thyroid Disease Classification", "Eye Disease Detection"
    ],
    "Computer Vision & Image Processing": [
        "Face Detection", "Face Recognition", "Gender Classification",
        "Object Detection", "Pose Estimation", "Robotics and Computer Integrated Manufacturing"
    ],
    "Natural Language Processing (NLP)": [
        "AirBnb reviews Sentimental Analysis", "Cyber-Bullying Prediction",
        "Document Clustering", "Fake News Detection", "Language Detection",
        "Message Spam Filtering", "Movie Review Sentiment Analysis",
        "News Article Topic Classification", "Sarcasm Detection",
        "Sentiment Analysis", "Twitter Hate Speech Detection"
    ],
    "Finance & Business Analytics": [
        "Bankruptcy Prediction", "Credit Card Default Prediction",
        "Credit Card Fraud Detection", "Customer Churn",
        "Customer Segmentation", "Mall Customer Segmentation",
        "Loan Approval Prediction", "Employee Attrition Prediction",
        "Stock Price Prediction"
    ],
    "Price Prediction & Regression": [
        "Avocado Price Prediction", "Car Price Prediction", "Diamond Price Prediction",
        "Flight Price Prediction", "Gold Price Prediction", "House Price Prediction",
        "Insurance Cost Prediction", "Rental Prices of AirBnb", "Salary Prediction"
    ],
    "General Classification & Prediction": [
        "Bike Sharing Demand Prediction", "Crop Yield Prediction",
        "Energy Consumption Forecasting", "Fuel Efficiency Prediction",
        "Iris Flower Classification", "Mushroom Edibility Classification",
        "Network Intrusion Detection System", "Rain Prediction",
        "Student Pass-Fail Prediction", "Titanic Survival Prediction",
        "Water Potability Classification", "Wine Quality Classification"
    ]
}

categorized = set(item for sublist in categories.values() for item in sublist)
uncategorized = set(dirs) - categorized
if uncategorized:
    categories["Other Projects"] = list(uncategorized)

readme_content = """<h1 align="center">Comprehensive Data Science & Machine Learning Projects</h1>

<p align="center">
  <img src="assets/data-science.png" alt="Project Overview" width="150">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
</p>

<p align="center">
  A massive, curated collection of beginner-to-advanced data science projects. These projects use real-world datasets and feature clear explanations, data preprocessing, exploratory data analysis, and machine learning/deep learning model implementations.
</p>

---

## 📖 What is this repository?

This repository is a goldmine for **data science enthusiasts, students, and professionals** looking to practice and hone their skills. Data Science is best learned by doing, and this repo provides a massive variety of real-world use cases. 

Here, you will find projects covering:
- **Data Cleaning and Preprocessing:** Handling missing values, encoding categorical features, scaling.
- **Exploratory Data Analysis (EDA):** Visualizing distributions, finding correlations, and gathering insights.
- **Machine Learning (ML):** Building models using algorithms like Random Forests, XGBoost, SVMs, Logistic Regression, etc.
- **Deep Learning (DL):** Utilizing Neural Networks for complex pattern recognition.
- **Natural Language Processing (NLP):** Analyzing text data, sentiment analysis, spam detection.
- **Computer Vision (CV):** Object detection, face recognition, and medical image analysis.

## 🚀 How to use this repository?

1. **Pick a Domain/Category:** Browse through the categories below (e.g., NLP, Finance, Healthcare) and find a project that interests you.
2. **Clone the Repository:**
   ```bash
   git clone https://github.com/tkarim45/Beginner-Data-Science-Projects.git
   cd Beginner-Data-Science-Projects
   ```
3. **Navigate to the Project:**
   ```bash
   cd "Name of the Project"
   ```
4. **Install Requirements:** (If a `requirements.txt` is available)
   ```bash
   pip install -r requirements.txt
   ```
5. **Run the Notebooks:** Open the Jupyter Notebooks inside the folder to see the code, run it cell by cell, and experiment with the models!
   ```bash
   jupyter notebook
   ```

---

## 📂 All Projects Categorized

"""

for cat, projs in categories.items():
    if not projs: continue
    readme_content += f"### {cat}\\n\\n"
    readme_content += "| Project Name | Link |\\n"
    readme_content += "|--------------|------|\\n"
    for p in sorted(projs):
        p_encoded = p.replace(" ", "%20")
        readme_content += f"| {p} | [{p}]({p_encoded}) |\\n"
    readme_content += "\\n"

readme_content += """
## 🤝 Contributing

Contributions are always welcome! If you have a new project, or if you want to improve an existing one, please refer to our [Contributing Guide](CONTRIBUTING.md).

## 📝 License

This project is licensed under the [MIT License](LICENSE) -- use it freely for learning, teaching, or building.

---
<p align="center">
  If this repository helped you in your learning journey, consider giving it a ⭐!
</p>
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme_content)

print("Generated README.md successfully.")
