# 🏗️ College Expense Predictor - System Architecture

## 📊 Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INPUT                               │
│  (Year, Month, Day, Rent, Food, Travel, Tuition, Miscellaneous)│
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATA PROCESSING LAYER                        │
├─────────────────────────────────────────────────────────────────┤
│  • Load CSV Dataset (100 unique records)                        │
│  • Validate data (no nulls, no duplicates)                      │
│  • Convert date formats                                         │
│  • Extract temporal features (Day, Quarter)                     │
│  • Encode categorical variables (Month → Number)                │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                  FEATURE ENGINEERING                            │
├─────────────────────────────────────────────────────────────────┤
│  Features Created:                                              │
│  • Year (2023-2024)                                            │
│  • Month_Encoded (0-11)                                        │
│  • Day (1-31)                                                  │
│  • Quarter (1-4)                                               │
│  • Rent, Food, Travel, Tuition, Miscellaneous                  │
│                                                                 │
│  Target Variable: Total_Expense                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    MACHINE LEARNING PIPELINE                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. TRAIN-TEST SPLIT (80-20)                                   │
│     ├── Training Set: 80 records                               │
│     └── Testing Set: 20 records                                │
│                                                                 │
│  2. MODEL TRAINING (3 Algorithms)                              │
│     ├── Random Forest Regressor                                │
│     │   └── n_estimators=100, max_depth=10                     │
│     ├── Gradient Boosting Regressor                            │
│     │   └── n_estimators=100                                   │
│     └── Linear Regression                                      │
│         └── Baseline model                                     │
│                                                                 │
│  3. MODEL EVALUATION                                           │
│     ├── MAE (Mean Absolute Error)                              │
│     ├── RMSE (Root Mean Square Error)                          │
│     └── R² Score (Coefficient of Determination)                │
│                                                                 │
│  4. BEST MODEL SELECTION                                       │
│     └── Select model with highest R² score                     │
│                                                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                ┌────────────┴────────────┐
                │                         │
                ▼                         ▼
┌──────────────────────────┐  ┌──────────────────────────┐
│     PREDICTION           │  │    VISUALIZATION         │
├──────────────────────────┤  ├──────────────────────────┤
│ • Predict Total Expense  │  │ • 9-Panel Dashboard      │
│ • Calculate accuracy     │  │ • Trend Analysis         │
│ • Compare with actual    │  │ • Correlation Heatmap    │
│ • Generate confidence    │  │ • Model Performance      │
└──────────┬───────────────┘  └──────────┬───────────────┘
           │                              │
           └──────────┬───────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│              AI RECOMMENDATION ENGINE                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  FOR EACH CATEGORY (Rent, Food, Travel, Tuition, Misc):        │
│                                                                 │
│  1. COMPARE with dataset average                               │
│  2. CALCULATE difference percentage                            │
│  3. ASSIGN priority:                                           │
│     • HIGH:   >20% above average                              │
│     • MEDIUM: 10-20% above average                            │
│     • GOOD:   ≤10% above average                              │
│                                                                 │
│  4. GENERATE category-specific tips                            │
│  5. CALCULATE potential savings                                │
│     • Apply achievability factors                              │
│     • Sum total potential savings                              │
│                                                                 │
│  6. PRIORITIZE actions by impact                               │
│                                                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                        OUTPUT LAYER                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Console Output:                                                │
│  ✓ Prediction results with accuracy                            │
│  ✓ Category-wise analysis                                      │
│  ✓ Priority recommendations                                    │
│  ✓ Potential savings (monthly & yearly)                        │
│  ✓ Actionable tips                                             │
│                                                                 │
│  Generated Files:                                               │
│  ✓ expense_analysis_dashboard.png (visualizations)             │
│  ✓ model_performance.png (ML metrics)                          │
│  ✓ expense_report.txt (detailed report)                        │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔄 System Workflow

```
START
  │
  ├─► Load Data from CSV
  │     │
  │     ├─► Validate (check nulls, duplicates)
  │     └─► Parse dates
  │
  ├─► Exploratory Analysis
  │     │
  │     ├─► Calculate statistics
  │     ├─► Identify patterns
  │     └─► Check data quality
  │
  ├─► Feature Engineering
  │     │
  │     ├─► Extract temporal features
  │     ├─► Encode categories
  │     └─► Create feature matrix
  │
  ├─► Train ML Models
  │     │
  │     ├─► Split train/test
  │     ├─► Train Random Forest
  │     ├─► Train Gradient Boosting
  │     ├─► Train Linear Regression
  │     ├─► Evaluate all models
  │     └─► Select best model
  │
  ├─► Generate Visualizations
  │     │
  │     ├─► Create 9 charts
  │     ├─► Save dashboard PNG
  │     └─► Save performance PNG
  │
  ├─► Make Prediction (User Input)
  │     │
  │     ├─► Process features
  │     ├─► Apply model
  │     └─► Return prediction
  │
  ├─► Generate Recommendations
  │     │
  │     ├─► Compare with averages
  │     ├─► Categorize priorities
  │     ├─► Calculate savings
  │     └─► Provide tips
  │
  └─► Create Report
        │
        ├─► Generate summary
        ├─► Save to file
        └─► Display results
          │
          ▼
        END
```

---

## 🧩 Component Architecture

```
┌───────────────────────────────────────────────────────────────┐
│                 CollegeExpensePredictor                       │
│                        (Main Class)                           │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│  Attributes:                                                  │
│  • data_path: str                                            │
│  • df: pandas.DataFrame                                      │
│  • model: ML Model object                                    │
│  • le_month: LabelEncoder                                    │
│  • feature_importance: DataFrame                             │
│                                                               │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│  Methods:                                                     │
│                                                               │
│  ┌─────────────────────────────────────────────────┐        │
│  │ load_data()                                      │        │
│  │ └─► Load CSV, parse dates, create features      │        │
│  └─────────────────────────────────────────────────┘        │
│                                                               │
│  ┌─────────────────────────────────────────────────┐        │
│  │ explore_data()                                   │        │
│  │ └─► Statistics, missing values, distributions   │        │
│  └─────────────────────────────────────────────────┘        │
│                                                               │
│  ┌─────────────────────────────────────────────────┐        │
│  │ visualize_data()                                 │        │
│  │ └─► Create 9-panel dashboard                    │        │
│  └─────────────────────────────────────────────────┘        │
│                                                               │
│  ┌─────────────────────────────────────────────────┐        │
│  │ train_model()                                    │        │
│  │ └─► Train 3 models, select best                 │        │
│  └─────────────────────────────────────────────────┘        │
│                                                               │
│  ┌─────────────────────────────────────────────────┐        │
│  │ visualize_model_performance()                    │        │
│  │ └─► Compare models, plot metrics                │        │
│  └─────────────────────────────────────────────────┘        │
│                                                               │
│  ┌─────────────────────────────────────────────────┐        │
│  │ predict_expense()                                │        │
│  │ └─► Make prediction for given inputs             │        │
│  └─────────────────────────────────────────────────┘        │
│                                                               │
│  ┌─────────────────────────────────────────────────┐        │
│  │ generate_recommendations()                       │        │
│  │ └─► Analyze expenses, provide tips               │        │
│  └─────────────────────────────────────────────────┘        │
│                                                               │
│  ┌─────────────────────────────────────────────────┐        │
│  │ create_expense_report()                          │        │
│  │ └─► Generate comprehensive report                │        │
│  └─────────────────────────────────────────────────┘        │
│                                                               │
└───────────────────────────────────────────────────────────────┘
```

---

## 📚 Technology Stack

```
┌─────────────────────────────────────────────────────────┐
│                    TECHNOLOGY STACK                     │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Programming Language:                                  │
│  └─► Python 3.8+                                       │
│                                                         │
│  Data Processing:                                       │
│  ├─► pandas (DataFrame operations)                     │
│  └─► numpy (Numerical computing)                       │
│                                                         │
│  Machine Learning:                                      │
│  └─► scikit-learn                                      │
│      ├─► RandomForestRegressor                         │
│      ├─► GradientBoostingRegressor                     │
│      ├─► LinearRegression                              │
│      ├─► LabelEncoder                                  │
│      └─► train_test_split                              │
│                                                         │
│  Visualization:                                         │
│  ├─► matplotlib (Charts, plots)                        │
│  └─► seaborn (Statistical graphics)                    │
│                                                         │
│  Interactive Analysis:                                  │
│  └─► Jupyter Notebook                                  │
│                                                         │
│  File Formats:                                          │
│  ├─► CSV (Data storage)                                │
│  ├─► PNG (Images, 300 DPI)                             │
│  └─► TXT (Reports)                                     │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 🎯 Recommendation Algorithm

```
FUNCTION generate_recommendations(user_expenses):
    
    // Step 1: Load dataset statistics
    dataset_averages = calculate_averages(dataset)
    
    // Step 2: Initialize recommendation list
    recommendations = []
    potential_savings = 0
    
    // Step 3: Analyze each category
    FOR EACH category IN [Rent, Food, Travel, Tuition, Misc]:
        
        user_expense = user_expenses[category]
        avg_expense = dataset_averages[category]
        difference = user_expense - avg_expense
        percentage_diff = (difference / avg_expense) * 100
        
        // Step 4: Categorize priority
        IF percentage_diff > 20:
            priority = "HIGH"
            achievability = 0.6  // 60% achievable
            
        ELSE IF percentage_diff > 10:
            priority = "MEDIUM"
            achievability = 0.5  // 50% achievable
            
        ELSE:
            priority = "GOOD"
            achievability = 0.0  // No savings needed
        
        // Step 5: Calculate potential savings
        IF priority != "GOOD":
            saving = difference * achievability
            potential_savings += saving
            
            // Step 6: Generate tips
            tips = get_category_tips(category, priority)
            
            // Step 7: Add to recommendations
            recommendations.append({
                'category': category,
                'priority': priority,
                'current': user_expense,
                'suggested': avg_expense,
                'savings': saving,
                'tips': tips
            })
    
    // Step 8: Calculate totals
    monthly_savings = potential_savings
    yearly_savings = monthly_savings * 12
    
    // Step 9: Sort by priority and savings
    recommendations.sort(key=lambda x: (priority_order[x.priority], x.savings))
    
    // Step 10: Return results
    RETURN recommendations, monthly_savings, yearly_savings

END FUNCTION
```

---

## 🔐 Data Security & Privacy

```
Data Handling:
├─► Local Processing: All data processed locally, no cloud uploads
├─► No PII Collection: Only expense amounts, no personal identifiers
├─► Anonymized IDs: Student IDs are generic (S001-S100)
└─► User Control: Users can modify/delete data anytime

File Security:
├─► Read-only CSV: Dataset file is read, not modified
├─► Local Storage: All outputs saved to local directory
└─► No Network: System works completely offline
```

---

## ⚡ Performance Metrics

```
System Performance:
├─► Data Loading: ~0.1 seconds (100 records)
├─► Model Training: ~2-5 seconds (3 models)
├─► Prediction: ~0.01 seconds (single prediction)
├─► Visualization: ~3-5 seconds (9 charts)
└─► Full Pipeline: ~10-15 seconds (complete analysis)

Model Accuracy:
├─► Expected R² Score: 0.90+ (90%+ variance explained)
├─► Expected MAE: ₹500-1000 (average error)
├─► Expected RMSE: ₹800-1500
└─► Prediction Confidence: 95%+

Memory Usage:
├─► Dataset: ~50 KB (100 records)
├─► Model Size: ~1-2 MB (trained models)
└─► Peak RAM: ~200-300 MB (during execution)
```

---

## 🔄 Update & Maintenance

```
To Update Dataset:
1. Add new records to CSV file
2. Maintain same column structure
3. Ensure no duplicates in Student_ID
4. Verify no null values
5. Re-run training

To Modify Recommendations:
1. Edit generate_recommendations() function
2. Adjust threshold multipliers (e.g., 1.1, 1.2)
3. Change achievability factors
4. Update tips dictionary

To Add New Models:
1. Import new model class
2. Add to models dictionary in train_model()
3. System will automatically evaluate and select best
```

---

Made with ❤️ for College Students | System Architecture v1.0
