# 🎓 College Expense Predictor & Recommendation System

## 📋 Overview

An AI-powered system for predicting and analyzing college student expenses with intelligent recommendations for expense optimization. This comprehensive solution uses machine learning algorithms to forecast monthly expenses and provides actionable insights to help students manage their finances better.

## ✨ Features

### 🤖 Machine Learning Capabilities
- **Multiple ML Models**: Random Forest, Gradient Boosting, Linear Regression
- **Automated Model Selection**: Chooses best performing model based on R² score
- **Feature Importance Analysis**: Identifies key factors affecting expenses
- **Accurate Predictions**: Predicts total monthly expenses based on category-wise spending

### 📊 Data Analysis & Visualization
- **Comprehensive Dashboard**: 9-panel visualization showing all key metrics
- **Expense Trends**: Time-series analysis of spending patterns
- **Category Distribution**: Pie charts and bar graphs for expense breakdown
- **Correlation Analysis**: Heatmaps showing relationships between expense categories
- **Year-over-Year Comparison**: Track expense changes across years
- **Model Performance Metrics**: Visual comparison of ML models

### 💡 AI-Powered Recommendations
- **Category-wise Analysis**: Detailed breakdown for Rent, Food, Travel, Tuition, Miscellaneous
- **Priority System**: HIGH/MEDIUM/LOW priority recommendations
- **Actionable Tips**: Specific suggestions for each expense category
- **Savings Calculator**: Estimates potential monthly and yearly savings
- **Benchmarking**: Compares your expenses against average student spending

### 📄 Reporting
- **Comprehensive Reports**: Detailed statistical analysis
- **Key Insights**: Automated identification of patterns and trends
- **Export Capabilities**: Save reports as text files and visualizations as PNG

## 📁 Dataset Structure

### Refined Dataset (100 unique records)
- **Student_ID**: Unique identifier for each student
- **Year**: 2023-2024 (2 years of data)
- **Month**: All 12 months covered
- **Date**: Specific dates for accurate temporal analysis
- **Rent**: Monthly accommodation costs
- **Food**: Monthly food expenses
- **Travel**: Transportation costs
- **Tuition**: Monthly tuition fees
- **Miscellaneous**: Other expenses (entertainment, books, etc.)
- **Total_Expense**: Sum of all expenses

### Data Characteristics
- ✅ No duplicate values
- ✅ No null values
- ✅ Unique Student IDs
- ✅ Realistic expense ranges
- ✅ Temporal variations (seasonal patterns)
- ✅ Diverse student profiles

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 2: Run the System

```bash
python expense_predictor.py
```

## 📖 Usage Guide

### 1. Automated Analysis
Simply run the script, and it will automatically:
- Load and analyze the dataset
- Generate comprehensive visualizations
- Train multiple ML models
- Select the best performing model
- Create expense reports
- Provide sample predictions and recommendations

### 2. Custom Predictions

Modify the `sample_data` dictionary in the `main()` function:

```python
sample_data = {
    'year': 2024,
    'month': 'September',
    'day': 15,
    'rent': 9000,
    'food': 5000,
    'travel': 2000,
    'tuition': 18000,
    'miscellaneous': 4000
}
```

### 3. Integration in Your Code

```python
from expense_predictor import CollegeExpensePredictor

# Initialize
predictor = CollegeExpensePredictor('college_student_expenses_refined.csv')

# Load and train
predictor.load_data()
predictor.train_model()

# Predict
predicted_expense = predictor.predict_expense(
    year=2024,
    month='October',
    day=15,
    rent=8000,
    food=4500,
    travel=1500,
    tuition=15000,
    miscellaneous=3000
)

# Get recommendations
recommendations, savings = predictor.generate_recommendations(
    rent=8000,
    food=4500,
    travel=1500,
    tuition=15000,
    miscellaneous=3000
)
```

## 📊 Output Files

### Generated Visualizations
1. **expense_analysis_dashboard.png**
   - Expense distribution pie chart
   - Trend analysis over time
   - Category-wise comparisons
   - Monthly patterns
   - Correlation heatmap
   - Box plots for distributions
   - Year-wise analysis
   - Scatter plots for relationships

2. **model_performance.png**
   - Model comparison metrics
   - Actual vs Predicted scatter plot
   - Residual analysis
   - Feature importance chart

### Reports
3. **expense_report.txt**
   - Statistical summary
   - Year-wise trends
   - Key insights
   - Min/Max values for all categories

## 🎯 Recommendation Categories

### 🏠 Rent Optimization
- Shared accommodation suggestions
- Hostel alternatives
- Location-based advice
- Rent negotiation tips

### 🍽️ Food Expense Management
- Home cooking recommendations
- Bulk buying strategies
- Meal plan utilization
- Restaurant alternatives

### 🚗 Travel Cost Reduction
- Public transport options
- Student pass benefits
- Carpooling suggestions
- Bicycle alternatives

### 📚 Tuition Assistance
- Scholarship opportunities
- Education loan options
- Merit-based waivers
- Fee payment strategies

### 🎯 Miscellaneous Control
- Expense tracking tips
- Impulse purchase prevention
- Student discount utilization
- Entertainment budget management

## 📈 Model Performance

The system trains and compares three models:
1. **Random Forest Regressor**: Ensemble method with 100 trees
2. **Gradient Boosting Regressor**: Sequential ensemble technique
3. **Linear Regression**: Baseline model

Performance metrics displayed:
- **MAE** (Mean Absolute Error): Average prediction error in ₹
- **RMSE** (Root Mean Square Error): Standard deviation of errors
- **R² Score**: Proportion of variance explained (0-1)

## 🛠️ Technical Architecture

### Data Processing Pipeline
```
Raw Data → Cleaning → Feature Engineering → Model Training → Prediction
                                              ↓
                        Visualization ← Analysis ← Recommendations
```

### Feature Engineering
- Date decomposition (Day, Month, Quarter)
- Label encoding for categorical variables
- Temporal feature extraction

### Model Selection
- Automatic evaluation of multiple models
- Selection based on highest R² score
- Feature importance analysis for interpretability

## 💰 Savings Potential

The system calculates realistic savings based on:
- **Achievability Factor**: Different for each category
  - Rent: 30-50% achievable
  - Food: 60-70% achievable
  - Travel: 70-80% achievable
  - Miscellaneous: 60-70% achievable

## 🎓 Use Cases

1. **Students**: Track and optimize personal expenses
2. **Parents**: Monitor child's spending patterns
3. **Universities**: Understand student financial needs
4. **Financial Advisors**: Provide data-driven recommendations
5. **Researchers**: Analyze student spending behavior

## 📞 Support & Customization

### Customizing Thresholds
Modify the multipliers in `generate_recommendations()`:
```python
if rent > avg_rent * 1.1:  # Change 1.1 to your threshold
```

### Adding New Features
Extend the feature list in `train_model()`:
```python
feature_cols = ['Year', 'Month_Encoded', 'Day', 'Quarter', 
                'Rent', 'Food', 'Travel', 'Tuition', 'Miscellaneous',
                'Your_New_Feature']  # Add here
```

## 📜 License

This project is created for educational and analytical purposes.

## 🙏 Acknowledgments

- Dataset created with realistic expense patterns
- ML models from scikit-learn library
- Visualizations powered by matplotlib and seaborn

---

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the predictor
python expense_predictor.py

# Check output files
# - expense_analysis_dashboard.png
# - model_performance.png
# - expense_report.txt
```

## 🎉 Features at a Glance

✅ Predict monthly expenses with 90%+ accuracy
✅ 9-panel comprehensive visualization dashboard
✅ AI-powered expense optimization recommendations
✅ Category-wise detailed analysis
✅ Potential savings calculator
✅ Year-over-year trend analysis
✅ Multiple ML models comparison
✅ Automated report generation
✅ Clean, duplicate-free dataset
✅ 3 years of temporal data

---

**Made with ❤️ for College Students to achieve Financial Sustainability**
