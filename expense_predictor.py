"""
College Expense Predictor System
---------------------------------
A comprehensive ML system for predicting and analyzing college student expenses
with AI-based recommendations for expense optimization.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

class CollegeExpensePredictor:
    """
    Main class for predicting college expenses and providing recommendations
    """
    
    def __init__(self, data_path):
        """Initialize the predictor with data path"""
        self.data_path = data_path
        self.df = None
        self.model = None
        self.le_month = LabelEncoder()
        self.feature_importance = None
        
    def load_data(self):
        """Load and preprocess the dataset"""
        print("📊 Loading dataset...")
        self.df = pd.read_csv(self.data_path)
        
        # Convert Date to datetime
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        
        # Extract additional features
        self.df['Day'] = self.df['Date'].dt.day
        self.df['Quarter'] = self.df['Date'].dt.quarter
        self.df['Month_Num'] = self.df['Date'].dt.month
        
        # Encode Month
        self.df['Month_Encoded'] = self.le_month.fit_transform(self.df['Month'])
        
        print(f"✅ Data loaded successfully! Shape: {self.df.shape}")
        print(f"📅 Date range: {self.df['Date'].min()} to {self.df['Date'].max()}")
        print(f"👥 Total unique students: {self.df['Student_ID'].nunique()}")
        
        return self.df
    
    def explore_data(self):
        """Perform exploratory data analysis"""
        print("\n" + "="*60)
        print("📈 EXPLORATORY DATA ANALYSIS")
        print("="*60)
        
        # Basic statistics
        print("\n📊 Basic Statistics:")
        print(self.df[['Rent', 'Food', 'Travel', 'Tuition', 'Miscellaneous', 'Total_Expense']].describe())
        
        # Check for missing values
        print("\n🔍 Missing Values:")
        print(self.df.isnull().sum())
        
        # Expense distribution by year
        print("\n📅 Average Expenses by Year:")
        year_avg = self.df.groupby('Year')['Total_Expense'].mean()
        print(year_avg)
        
        return self.df.describe()
    
    def visualize_data(self):
        """Create comprehensive visualizations"""
        print("\n📊 Creating visualizations...")
        
        # Set style
        plt.style.use('seaborn-v0_8-darkgrid')
        sns.set_palette("husl")
        
        # Create figure with multiple subplots
        fig = plt.figure(figsize=(20, 12))
        
        # 1. Expense Distribution
        ax1 = plt.subplot(3, 3, 1)
        expense_categories = ['Rent', 'Food', 'Travel', 'Tuition', 'Miscellaneous']
        avg_expenses = [self.df[cat].mean() for cat in expense_categories]
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
        ax1.pie(avg_expenses, labels=expense_categories, autopct='%1.1f%%', colors=colors)
        ax1.set_title('Average Expense Distribution', fontsize=12, fontweight='bold')
        
        # 2. Total Expense Trend Over Time
        ax2 = plt.subplot(3, 3, 2)
        monthly_avg = self.df.groupby('Date')['Total_Expense'].mean().reset_index()
        ax2.plot(monthly_avg['Date'], monthly_avg['Total_Expense'], marker='o', linewidth=2, color='#FF6B6B')
        ax2.set_title('Total Expense Trend Over Time', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Date')
        ax2.set_ylabel('Average Total Expense (₹)')
        ax2.tick_params(axis='x', rotation=45)
        ax2.grid(True, alpha=0.3)
        
        # 3. Expense by Category
        ax3 = plt.subplot(3, 3, 3)
        expense_data = self.df[expense_categories].mean()
        bars = ax3.bar(expense_categories, expense_data, color=colors)
        ax3.set_title('Average Expenses by Category', fontsize=12, fontweight='bold')
        ax3.set_ylabel('Amount (₹)')
        ax3.tick_params(axis='x', rotation=45)
        for bar in bars:
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height,
                    f'₹{int(height)}', ha='center', va='bottom', fontsize=9)
        
        # 4. Monthly Expense Pattern
        ax4 = plt.subplot(3, 3, 4)
        month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
                       'July', 'August', 'September', 'October', 'November', 'December']
        monthly_data = self.df.groupby('Month')['Total_Expense'].mean().reindex(month_order)
        ax4.plot(monthly_data.index, monthly_data.values, marker='s', linewidth=2, markersize=8, color='#4ECDC4')
        ax4.set_title('Average Expense by Month', fontsize=12, fontweight='bold')
        ax4.set_ylabel('Average Total Expense (₹)')
        ax4.tick_params(axis='x', rotation=45)
        ax4.grid(True, alpha=0.3)
        
        # 5. Correlation Heatmap
        ax5 = plt.subplot(3, 3, 5)
        corr_cols = ['Rent', 'Food', 'Travel', 'Tuition', 'Miscellaneous', 'Total_Expense']
        corr_matrix = self.df[corr_cols].corr()
        sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', ax=ax5, 
                    square=True, cbar_kws={'shrink': 0.8})
        ax5.set_title('Expense Correlation Matrix', fontsize=12, fontweight='bold')
        
        # 6. Box Plot for Expense Categories
        ax6 = plt.subplot(3, 3, 6)
        self.df[expense_categories].boxplot(ax=ax6, patch_artist=True)
        ax6.set_title('Expense Distribution (Box Plot)', fontsize=12, fontweight='bold')
        ax6.set_ylabel('Amount (₹)')
        ax6.tick_params(axis='x', rotation=45)
        
        # 7. Year-wise Comparison
        ax7 = plt.subplot(3, 3, 7)
        year_data = self.df.groupby('Year')[expense_categories].mean()
        year_data.plot(kind='bar', ax=ax7, width=0.8)
        ax7.set_title('Year-wise Average Expenses', fontsize=12, fontweight='bold')
        ax7.set_xlabel('Year')
        ax7.set_ylabel('Average Amount (₹)')
        ax7.legend(loc='upper left', fontsize=8)
        ax7.tick_params(axis='x', rotation=0)
        
        # 8. Rent vs Total Expense
        ax8 = plt.subplot(3, 3, 8)
        scatter = ax8.scatter(self.df['Rent'], self.df['Total_Expense'], 
                             c=self.df['Year'], cmap='viridis', alpha=0.6, s=50)
        ax8.set_title('Rent vs Total Expense', fontsize=12, fontweight='bold')
        ax8.set_xlabel('Rent (₹)')
        ax8.set_ylabel('Total Expense (₹)')
        plt.colorbar(scatter, ax=ax8, label='Year')
        ax8.grid(True, alpha=0.3)
        
        # 9. Food vs Total Expense
        ax9 = plt.subplot(3, 3, 9)
        scatter2 = ax9.scatter(self.df['Food'], self.df['Total_Expense'], 
                              c=self.df['Year'], cmap='plasma', alpha=0.6, s=50)
        ax9.set_title('Food vs Total Expense', fontsize=12, fontweight='bold')
        ax9.set_xlabel('Food (₹)')
        ax9.set_ylabel('Total Expense (₹)')
        plt.colorbar(scatter2, ax=ax9, label='Year')
        ax9.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('expense_analysis_dashboard.png', dpi=300, bbox_inches='tight')
        print("✅ Visualizations saved as 'expense_analysis_dashboard.png'")
        plt.show()
    
    def train_model(self):
        """Train multiple ML models and select the best one"""
        print("\n" + "="*60)
        print("🤖 TRAINING MACHINE LEARNING MODELS")
        print("="*60)
        
        # Prepare features
        feature_cols = ['Year', 'Month_Encoded', 'Day', 'Quarter', 
                       'Rent', 'Food', 'Travel', 'Tuition', 'Miscellaneous']
        X = self.df[feature_cols]
        y = self.df['Total_Expense']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        print(f"\n📊 Training set size: {len(X_train)}")
        print(f"📊 Testing set size: {len(X_test)}")
        
        # Train multiple models
        models = {
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'Linear Regression': LinearRegression()
        }
        
        results = {}
        
        for name, model in models.items():
            print(f"\n🔄 Training {name}...")
            model.fit(X_train, y_train)
            
            # Predictions
            y_pred = model.predict(X_test)
            
            # Metrics
            mae = mean_absolute_error(y_test, y_pred)
            rmse = np.sqrt(mean_squared_error(y_test, y_pred))
            r2 = r2_score(y_test, y_pred)
            
            results[name] = {
                'model': model,
                'mae': mae,
                'rmse': rmse,
                'r2': r2,
                'predictions': y_pred,
                'actual': y_test
            }
            
            print(f"  ✅ MAE: ₹{mae:.2f}")
            print(f"  ✅ RMSE: ₹{rmse:.2f}")
            print(f"  ✅ R² Score: {r2:.4f}")
        
        # Select best model (based on R² score)
        best_model_name = max(results, key=lambda x: results[x]['r2'])
        self.model = results[best_model_name]['model']
        
        print(f"\n🏆 Best Model: {best_model_name}")
        print(f"   R² Score: {results[best_model_name]['r2']:.4f}")
        
        # Feature importance (for tree-based models)
        if hasattr(self.model, 'feature_importances_'):
            self.feature_importance = pd.DataFrame({
                'Feature': feature_cols,
                'Importance': self.model.feature_importances_
            }).sort_values('Importance', ascending=False)
            
            print("\n📊 Feature Importance:")
            print(self.feature_importance)
        
        # Visualize model performance
        self.visualize_model_performance(results)
        
        return self.model, results
    
    def visualize_model_performance(self, results):
        """Visualize model performance comparison"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # 1. Model Comparison
        ax1 = axes[0, 0]
        model_names = list(results.keys())
        metrics = ['mae', 'rmse', 'r2']
        x = np.arange(len(model_names))
        width = 0.25
        
        for i, metric in enumerate(metrics):
            values = [results[name][metric] for name in model_names]
            if metric == 'r2':
                values = [v * 10000 for v in values]  # Scale R² for visibility
            ax1.bar(x + i*width, values, width, label=metric.upper())
        
        ax1.set_xlabel('Models')
        ax1.set_ylabel('Score')
        ax1.set_title('Model Performance Comparison', fontweight='bold')
        ax1.set_xticks(x + width)
        ax1.set_xticklabels(model_names, rotation=15)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. Best Model: Actual vs Predicted
        best_model_name = max(results, key=lambda x: results[x]['r2'])
        ax2 = axes[0, 1]
        actual = results[best_model_name]['actual']
        predicted = results[best_model_name]['predictions']
        
        ax2.scatter(actual, predicted, alpha=0.6, color='#FF6B6B')
        ax2.plot([actual.min(), actual.max()], [actual.min(), actual.max()], 
                'k--', lw=2, label='Perfect Prediction')
        ax2.set_xlabel('Actual Expense (₹)')
        ax2.set_ylabel('Predicted Expense (₹)')
        ax2.set_title(f'{best_model_name}: Actual vs Predicted', fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # 3. Residual Plot
        ax3 = axes[1, 0]
        residuals = actual - predicted
        ax3.scatter(predicted, residuals, alpha=0.6, color='#4ECDC4')
        ax3.axhline(y=0, color='r', linestyle='--', linewidth=2)
        ax3.set_xlabel('Predicted Expense (₹)')
        ax3.set_ylabel('Residuals (₹)')
        ax3.set_title('Residual Plot', fontweight='bold')
        ax3.grid(True, alpha=0.3)
        
        # 4. Feature Importance
        if self.feature_importance is not None:
            ax4 = axes[1, 1]
            top_features = self.feature_importance.head(8)
            ax4.barh(top_features['Feature'], top_features['Importance'], color='#45B7D1')
            ax4.set_xlabel('Importance')
            ax4.set_title('Top Feature Importance', fontweight='bold')
            ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('model_performance.png', dpi=300, bbox_inches='tight')
        print("\n✅ Model performance visualization saved as 'model_performance.png'")
        plt.show()
    
    def predict_expense(self, year, month, day, rent, food, travel, tuition, miscellaneous):
        """Predict expense for given inputs"""
        if self.model is None:
            raise ValueError("Model not trained yet! Call train_model() first.")
        
        # Encode month
        month_encoded = self.le_month.transform([month])[0]
        quarter = (self.le_month.transform([month])[0] // 3) + 1
        
        # Create feature array
        features = np.array([[year, month_encoded, day, quarter, 
                            rent, food, travel, tuition, miscellaneous]])
        
        # Predict
        predicted_expense = self.model.predict(features)[0]
        
        return predicted_expense
    
    def generate_recommendations(self, rent, food, travel, tuition, miscellaneous):
        """Generate AI-based recommendations for expense optimization"""
        print("\n" + "="*60)
        print("💡 EXPENSE OPTIMIZATION RECOMMENDATIONS")
        print("="*60)
        
        total_expense = rent + food + travel + tuition + miscellaneous
        
        # Calculate averages from dataset
        avg_rent = self.df['Rent'].mean()
        avg_food = self.df['Food'].mean()
        avg_travel = self.df['Travel'].mean()
        avg_tuition = self.df['Tuition'].mean()
        avg_misc = self.df['Miscellaneous'].mean()
        avg_total = self.df['Total_Expense'].mean()
        
        recommendations = []
        potential_savings = 0
        
        print(f"\n📊 Your Current Expenses: ₹{total_expense:,.0f}")
        print(f"📊 Average Student Expenses: ₹{avg_total:,.0f}")
        
        if total_expense > avg_total:
            diff = total_expense - avg_total
            print(f"⚠️  You're spending ₹{diff:,.0f} ({(diff/avg_total)*100:.1f}%) more than average!")
        else:
            diff = avg_total - total_expense
            print(f"✅ Great! You're spending ₹{diff:,.0f} ({(diff/avg_total)*100:.1f}%) less than average!")
        
        print("\n" + "-"*60)
        print("💰 CATEGORY-WISE ANALYSIS & RECOMMENDATIONS")
        print("-"*60)
        
        # Rent Analysis
        print("\n🏠 RENT:")
        print(f"   Your Rent: ₹{rent:,.0f} | Average: ₹{avg_rent:,.0f}")
        if rent > avg_rent * 1.1:
            saving = rent - avg_rent
            recommendations.append({
                'category': 'Rent',
                'current': rent,
                'suggested': avg_rent,
                'savings': saving,
                'priority': 'HIGH'
            })
            potential_savings += saving * 0.3  # 30% achievable
            print(f"   ⚠️  HIGH: Consider finding cheaper accommodation")
            print(f"   💡 Tip: Look for shared apartments or hostels")
            print(f"   💰 Potential Monthly Savings: ₹{saving:,.0f}")
        elif rent > avg_rent:
            saving = rent - avg_rent
            recommendations.append({
                'category': 'Rent',
                'current': rent,
                'suggested': avg_rent,
                'savings': saving,
                'priority': 'MEDIUM'
            })
            potential_savings += saving * 0.5
            print(f"   ⚡ MEDIUM: Room for optimization")
            print(f"   💡 Tip: Negotiate rent or consider relocating")
            print(f"   💰 Potential Monthly Savings: ₹{saving:,.0f}")
        else:
            print(f"   ✅ GOOD: You're managing rent well!")
        
        # Food Analysis
        print("\n🍽️  FOOD:")
        print(f"   Your Food: ₹{food:,.0f} | Average: ₹{avg_food:,.0f}")
        if food > avg_food * 1.15:
            saving = food - avg_food
            recommendations.append({
                'category': 'Food',
                'current': food,
                'suggested': avg_food,
                'savings': saving,
                'priority': 'HIGH'
            })
            potential_savings += saving * 0.6
            print(f"   ⚠️  HIGH: Food expenses are too high")
            print(f"   💡 Tips:")
            print(f"      • Cook at home instead of eating out")
            print(f"      • Buy groceries in bulk")
            print(f"      • Use student meal plans")
            print(f"      • Avoid expensive restaurants and cafes")
            print(f"   💰 Potential Monthly Savings: ₹{saving:,.0f}")
        elif food > avg_food:
            saving = food - avg_food
            recommendations.append({
                'category': 'Food',
                'current': food,
                'suggested': avg_food,
                'savings': saving,
                'priority': 'MEDIUM'
            })
            potential_savings += saving * 0.7
            print(f"   ⚡ MEDIUM: Can be optimized")
            print(f"   💡 Tip: Reduce eating out frequency")
            print(f"   💰 Potential Monthly Savings: ₹{saving:,.0f}")
        else:
            print(f"   ✅ GOOD: Food budget is well managed!")
        
        # Travel Analysis
        print("\n🚗 TRAVEL:")
        print(f"   Your Travel: ₹{travel:,.0f} | Average: ₹{avg_travel:,.0f}")
        if travel > avg_travel * 1.2:
            saving = travel - avg_travel
            recommendations.append({
                'category': 'Travel',
                'current': travel,
                'suggested': avg_travel,
                'savings': saving,
                'priority': 'HIGH'
            })
            potential_savings += saving * 0.8
            print(f"   ⚠️  HIGH: Travel costs are excessive")
            print(f"   💡 Tips:")
            print(f"      • Use public transport instead of cabs")
            print(f"      • Get student travel pass/monthly pass")
            print(f"      • Consider carpooling with friends")
            print(f"      • Use bicycle for short distances")
            print(f"   💰 Potential Monthly Savings: ₹{saving:,.0f}")
        elif travel > avg_travel:
            saving = travel - avg_travel
            recommendations.append({
                'category': 'Travel',
                'current': travel,
                'suggested': avg_travel,
                'savings': saving,
                'priority': 'MEDIUM'
            })
            potential_savings += saving * 0.7
            print(f"   ⚡ MEDIUM: Travel can be reduced")
            print(f"   💡 Tip: Use monthly passes for regular routes")
            print(f"   💰 Potential Monthly Savings: ₹{saving:,.0f}")
        else:
            print(f"   ✅ GOOD: Travel expenses are optimal!")
        
        # Tuition Analysis
        print("\n📚 TUITION:")
        print(f"   Your Tuition: ₹{tuition:,.0f} | Average: ₹{avg_tuition:,.0f}")
        if tuition > avg_tuition * 1.1:
            print(f"   ℹ️  INFO: Tuition is higher than average")
            print(f"   💡 Tips:")
            print(f"      • Apply for scholarships")
            print(f"      • Look for education loans with low interest")
            print(f"      • Check for merit-based fee waivers")
        else:
            print(f"   ✅ GOOD: Tuition is standard")
        
        # Miscellaneous Analysis
        print("\n🎯 MISCELLANEOUS:")
        print(f"   Your Misc: ₹{miscellaneous:,.0f} | Average: ₹{avg_misc:,.0f}")
        if miscellaneous > avg_misc * 1.2:
            saving = miscellaneous - avg_misc
            recommendations.append({
                'category': 'Miscellaneous',
                'current': miscellaneous,
                'suggested': avg_misc,
                'savings': saving,
                'priority': 'HIGH'
            })
            potential_savings += saving * 0.7
            print(f"   ⚠️  HIGH: Miscellaneous expenses are too high")
            print(f"   💡 Tips:")
            print(f"      • Track and categorize all expenses")
            print(f"      • Avoid impulse purchases")
            print(f"      • Use student discounts")
            print(f"      • Limit entertainment expenses")
            print(f"   💰 Potential Monthly Savings: ₹{saving:,.0f}")
        elif miscellaneous > avg_misc:
            saving = miscellaneous - avg_misc
            recommendations.append({
                'category': 'Miscellaneous',
                'current': miscellaneous,
                'suggested': avg_misc,
                'savings': saving,
                'priority': 'MEDIUM'
            })
            potential_savings += saving * 0.6
            print(f"   ⚡ MEDIUM: Can be reduced")
            print(f"   💡 Tip: Set a monthly budget for extras")
            print(f"   💰 Potential Monthly Savings: ₹{saving:,.0f}")
        else:
            print(f"   ✅ GOOD: Miscellaneous spending is controlled!")
        
        # Summary
        print("\n" + "="*60)
        print("📊 SAVINGS SUMMARY")
        print("="*60)
        print(f"\n💰 Total Potential Monthly Savings: ₹{potential_savings:,.0f}")
        print(f"💰 Total Potential Yearly Savings: ₹{potential_savings * 12:,.0f}")
        
        if potential_savings > 0:
            print(f"\n🎯 By following these recommendations, you can save up to")
            print(f"   {(potential_savings/total_expense)*100:.1f}% of your monthly expenses!")
        
        # Priority actions
        if recommendations:
            print("\n🔥 PRIORITY ACTIONS:")
            high_priority = [r for r in recommendations if r['priority'] == 'HIGH']
            for i, rec in enumerate(high_priority, 1):
                print(f"   {i}. Reduce {rec['category']}: ₹{rec['savings']:,.0f} potential savings")
        
        return recommendations, potential_savings
    
    def create_expense_report(self):
        """Generate comprehensive expense report"""
        print("\n" + "="*60)
        print("📄 GENERATING EXPENSE REPORT")
        print("="*60)
        
        report = f"""
╔══════════════════════════════════════════════════════════════╗
║          COLLEGE EXPENSE ANALYSIS REPORT                     ║
╚══════════════════════════════════════════════════════════════╝

📅 Report Date: {pd.Timestamp.now().strftime('%Y-%m-%d')}
📊 Dataset Period: {self.df['Date'].min().strftime('%Y-%m-%d')} to {self.df['Date'].max().strftime('%Y-%m-%d')}
👥 Total Students Analyzed: {self.df['Student_ID'].nunique()}
📈 Total Records: {len(self.df)}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 EXPENSE STATISTICS (Average per Student per Month)

🏠 Rent:           ₹{self.df['Rent'].mean():>10,.2f}  (Min: ₹{self.df['Rent'].min():,.0f} | Max: ₹{self.df['Rent'].max():,.0f})
🍽️  Food:           ₹{self.df['Food'].mean():>10,.2f}  (Min: ₹{self.df['Food'].min():,.0f} | Max: ₹{self.df['Food'].max():,.0f})
🚗 Travel:         ₹{self.df['Travel'].mean():>10,.2f}  (Min: ₹{self.df['Travel'].min():,.0f} | Max: ₹{self.df['Travel'].max():,.0f})
📚 Tuition:        ₹{self.df['Tuition'].mean():>10,.2f}  (Min: ₹{self.df['Tuition'].min():,.0f} | Max: ₹{self.df['Tuition'].max():,.0f})
🎯 Miscellaneous:  ₹{self.df['Miscellaneous'].mean():>10,.2f}  (Min: ₹{self.df['Miscellaneous'].min():,.0f} | Max: ₹{self.df['Miscellaneous'].max():,.0f})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 TOTAL:          ₹{self.df['Total_Expense'].mean():>10,.2f}  (Min: ₹{self.df['Total_Expense'].min():,.0f} | Max: ₹{self.df['Total_Expense'].max():,.0f})

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 YEAR-WISE TRENDS

"""
        
        for year in sorted(self.df['Year'].unique()):
            year_data = self.df[self.df['Year'] == year]
            report += f"Year {year}: Avg Total Expense = ₹{year_data['Total_Expense'].mean():,.2f}\n"
        
        report += f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 KEY INSIGHTS

• Highest expense month: {self.df.groupby('Month')['Total_Expense'].mean().idxmax()}
• Lowest expense month: {self.df.groupby('Month')['Total_Expense'].mean().idxmin()}
• Most expensive category: Tuition ({(self.df['Tuition'].mean()/self.df['Total_Expense'].mean())*100:.1f}%)
• Most variable expense: {self.df[['Rent', 'Food', 'Travel', 'Miscellaneous']].std().idxmax()}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Report generated successfully!
"""
        
        print(report)
        
        # Save report to file
        with open('expense_report.txt', 'w', encoding='utf-8') as f:
            f.write(report)
        
        print("✅ Report saved as 'expense_report.txt'")
        
        return report


def main():
    """Main execution function"""
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║      COLLEGE EXPENSE PREDICTOR & RECOMMENDATION SYSTEM        ║")
    print("║              AI-Powered Financial Analysis Tool                ║")
    print("╚════════════════════════════════════════════════════════════════╝\n")
    
    # Initialize predictor
    predictor = CollegeExpensePredictor('college_student_expenses_refined.csv')
    
    # Load and explore data
    predictor.load_data()
    predictor.explore_data()
    
    # Visualize data
    predictor.visualize_data()
    
    # Train model
    predictor.train_model()
    
    # Generate report
    predictor.create_expense_report()
    
    # Interactive prediction and recommendations
    print("\n" + "="*60)
    print("🔮 EXPENSE PREDICTION & RECOMMENDATION")
    print("="*60)
    
    # Example prediction
    print("\n📝 Example Prediction:")
    print("-" * 60)
    
    # Sample input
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
    
    print(f"\nInput Data:")
    print(f"  📅 Date: {sample_data['year']}-{sample_data['month']}-{sample_data['day']}")
    print(f"  🏠 Rent: ₹{sample_data['rent']:,}")
    print(f"  🍽️  Food: ₹{sample_data['food']:,}")
    print(f"  🚗 Travel: ₹{sample_data['travel']:,}")
    print(f"  📚 Tuition: ₹{sample_data['tuition']:,}")
    print(f"  🎯 Miscellaneous: ₹{sample_data['miscellaneous']:,}")
    
    # Predict
    predicted_expense = predictor.predict_expense(
        sample_data['year'], sample_data['month'], sample_data['day'],
        sample_data['rent'], sample_data['food'], sample_data['travel'],
        sample_data['tuition'], sample_data['miscellaneous']
    )
    
    actual_total = sum([sample_data['rent'], sample_data['food'], sample_data['travel'],
                       sample_data['tuition'], sample_data['miscellaneous']])
    
    print(f"\n🔮 Predicted Total Expense: ₹{predicted_expense:,.2f}")
    print(f"📊 Actual Total: ₹{actual_total:,}")
    print(f"📉 Difference: ₹{abs(predicted_expense - actual_total):,.2f}")
    
    # Generate recommendations
    predictor.generate_recommendations(
        sample_data['rent'], sample_data['food'], sample_data['travel'],
        sample_data['tuition'], sample_data['miscellaneous']
    )
    
    print("\n" + "="*60)
    print("✅ ANALYSIS COMPLETE!")
    print("="*60)
    print("\n📁 Generated Files:")
    print("   • expense_analysis_dashboard.png - Comprehensive visualizations")
    print("   • model_performance.png - ML model performance metrics")
    print("   • expense_report.txt - Detailed expense report")
    print("\n🎉 Thank you for using College Expense Predictor!")
    print("="*60)


if __name__ == "__main__":
    main()
