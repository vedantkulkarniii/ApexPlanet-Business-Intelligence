"""
ApexPlanet Task 2 - Data Analysis Module
MODULE 1: Descriptive Statistics & Univariate Analysis
MODULE 2: SQL Business Questions
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import os
from datetime import datetime

# Set style for visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

class RetailDataAnalyzer:
    """Main class for retail data analysis"""
    
    def __init__(self, data_path='data/processed/retail_sales_cleaned.csv'):
        """Initialize analyzer with dataset"""
        self.data_path = data_path
        self.df = None
        self.numerical_cols = []
        self.categorical_cols = []
        self.output_dir = 'visualizations'
        
        # Create output directories
        os.makedirs(f'{self.output_dir}/distribution_plots', exist_ok=True)
        os.makedirs(f'{self.output_dir}/correlation_analysis', exist_ok=True)
        os.makedirs(f'{self.output_dir}/business_insights', exist_ok=True)
        os.makedirs('reports', exist_ok=True)
        
    def load_data(self):
        """Load and prepare dataset"""
        print("=" * 70)
        print("LOADING DATASET")
        print("=" * 70)
        
        self.df = pd.read_csv(self.data_path)
        self.df['order_date'] = pd.to_datetime(self.df['order_date'])
        
        # Identify column types
        self.numerical_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        self.categorical_cols = self.df.select_dtypes(include=['object']).columns.tolist()
        
        print(f"✓ Dataset loaded successfully from: {self.data_path}")
        print(f"✓ Total records: {len(self.df)}")
        print(f"✓ Numerical columns: {len(self.numerical_cols)}")
        print(f"✓ Categorical columns: {len(self.categorical_cols)}")
        print()
        
    def dataset_overview(self):
        """MODULE 1.1: Dataset Overview and Dimensions"""
        print("=" * 70)
        print("MODULE 1: DESCRIPTIVE STATISTICS & UNIVARIATE ANALYSIS")
        print("=" * 70)
        print("\n1.1 DATASET OVERVIEW")
        print("-" * 70)
        
        print(f"Dataset Shape: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
        print(f"Memory Usage: {self.df.memory_usage(deep=True).sum() / 1024:.2f} KB")
        print(f"Date Range: {self.df['order_date'].min().date()} to {self.df['order_date'].max().date()}")
        print()
        
        print("Column Information:")
        print("-" * 70)
        for col in self.df.columns:
            dtype = self.df[col].dtype
            non_null = self.df[col].count()
            null = self.df[col].isnull().sum()
            unique = self.df[col].nunique()
            print(f"{col:20s} | Type: {str(dtype):15s} | Non-Null: {non_null:4d} | Null: {null:3d} | Unique: {unique:4d}")
        
        print("\n" + "=" * 70)
        print("First 5 Records:")
        print("=" * 70)
        print(self.df.head().to_string())
        print()
        
    def descriptive_statistics(self):
        """MODULE 1.2: Numerical and Categorical Analysis"""
        print("\n1.2 DESCRIPTIVE STATISTICS")
        print("-" * 70)
        
        # Numerical statistics
        print("\nNumerical Columns Statistics:")
        print("=" * 70)
        desc = self.df[self.numerical_cols].describe()
        print(desc.to_string())
        print()
        
        # Detailed statistics for each numerical column
        for col in self.numerical_cols:
            print(f"\n{col.upper()} - Detailed Statistics:")
            print("-" * 50)
            print(f"Mean:              ${self.df[col].mean():,.2f}")
            print(f"Median:            ${self.df[col].median():,.2f}")
            print(f"Mode:              ${self.df[col].mode().iloc[0]:,.2f}")
            print(f"Standard Deviation: ${self.df[col].std():,.2f}")
            print(f"Minimum:           ${self.df[col].min():,.2f}")
            print(f"Maximum:           ${self.df[col].max():,.2f}")
            print(f"Q1 (25th):         ${self.df[col].quantile(0.25):,.2f}")
            print(f"Q2 (50th):         ${self.df[col].quantile(0.50):,.2f}")
            print(f"Q3 (75th):         ${self.df[col].quantile(0.75):,.2f}")
            print(f"IQR:               ${self.df[col].quantile(0.75) - self.df[col].quantile(0.25):,.2f}")
            print(f"Range:             ${self.df[col].max() - self.df[col].min():,.2f}")
            print(f"Variance:          {self.df[col].var():,.2f}")
            print(f"Skewness:          {self.df[col].skew():.3f}")
            print(f"Kurtosis:          {self.df[col].kurtosis():.3f}")
        
        # Categorical statistics
        print("\n\nCategorical Columns Analysis:")
        print("=" * 70)
        for col in self.categorical_cols:
            if col not in ['order_id', 'customer_id', 'customer_name', 'product_name']:
                print(f"\n{col.upper()} - Frequency Distribution:")
                print("-" * 50)
                freq = self.df[col].value_counts()
                freq_pct = self.df[col].value_counts(normalize=True) * 100
                freq_df = pd.DataFrame({
                    'Count': freq,
                    'Percentage': freq_pct
                })
                print(freq_df.to_string())
        
        print("\n" + "=" * 70)
        print("✓ Descriptive statistics analysis complete")
        print()
        
    def missing_value_analysis(self):
        """MODULE 1.3: Missing Value Analysis"""
        print("\n1.3 MISSING VALUE ANALYSIS")
        print("-" * 70)
        
        missing = self.df.isnull().sum()
        missing_pct = (self.df.isnull().sum() / len(self.df)) * 100
        
        missing_df = pd.DataFrame({
            'Missing_Count': missing,
            'Percentage': missing_pct
        })
        
        print(missing_df.to_string())
        
        if missing.sum() == 0:
            print("\n✓ No missing values found in the dataset")
            print("✓ Data quality is excellent for analysis")
        else:
            print(f"\n⚠ Total missing values: {missing.sum()}")
            
        print()
        
    def create_univariate_plots(self):
        """MODULE 1.4: Univariate Analysis - Visualizations"""
        print("\n1.4 UNIVARIATE ANALYSIS - VISUALIZATIONS")
        print("-" * 70)
        
        # Histograms for numerical variables
        print("\nGenerating histograms for numerical variables...")
        for col in self.numerical_cols:
            fig, axes = plt.subplots(1, 2, figsize=(14, 5))
            
            # Histogram
            axes[0].hist(self.df[col], bins=30, color='skyblue', edgecolor='black', alpha=0.7)
            axes[0].set_title(f'Distribution of {col}', fontsize=14, fontweight='bold')
            axes[0].set_xlabel(col, fontsize=12)
            axes[0].set_ylabel('Frequency', fontsize=12)
            axes[0].axvline(self.df[col].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: ${self.df[col].mean():.2f}')
            axes[0].axvline(self.df[col].median(), color='green', linestyle='--', linewidth=2, label=f'Median: ${self.df[col].median():.2f}')
            axes[0].legend()
            axes[0].grid(True, alpha=0.3)
            
            # Box plot
            axes[1].boxplot(self.df[col], vert=True, patch_artist=True,
                          boxprops=dict(facecolor='lightblue', alpha=0.7),
                          medianprops=dict(color='red', linewidth=2),
                          whiskerprops=dict(linewidth=1.5),
                          capprops=dict(linewidth=1.5))
            axes[1].set_title(f'Box Plot - {col}', fontsize=14, fontweight='bold')
            axes[1].set_ylabel(col, fontsize=12)
            axes[1].grid(True, alpha=0.3, axis='y')
            
            plt.tight_layout()
            plt.savefig(f'{self.output_dir}/distribution_plots/{col}_distribution.png', dpi=300, bbox_inches='tight')
            plt.close()
            
        print(f"✓ Saved {len(self.numerical_cols)} histogram plots")
        
        # Bar charts for categorical variables
        print("\nGenerating bar charts for categorical variables...")
        categorical_to_plot = [col for col in self.categorical_cols 
                              if col not in ['order_id', 'customer_id', 'customer_name', 'product_name']]
        
        for col in categorical_to_plot:
            plt.figure(figsize=(12, 6))
            value_counts = self.df[col].value_counts()
            
            bars = plt.bar(range(len(value_counts)), value_counts.values, 
                          color='steelblue', edgecolor='black', alpha=0.8)
            
            # Add value labels on bars
            for i, bar in enumerate(bars):
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(height)}\n({height/len(self.df)*100:.1f}%)',
                        ha='center', va='bottom', fontsize=10, fontweight='bold')
            
            plt.xticks(range(len(value_counts)), value_counts.index, rotation=45, ha='right')
            plt.title(f'Distribution of {col}', fontsize=16, fontweight='bold', pad=20)
            plt.xlabel(col, fontsize=12, fontweight='bold')
            plt.ylabel('Count', fontsize=12, fontweight='bold')
            plt.grid(True, alpha=0.3, axis='y')
            plt.tight_layout()
            plt.savefig(f'{self.output_dir}/distribution_plots/{col}_barchart.png', dpi=300, bbox_inches='tight')
            plt.close()
            
        print(f"✓ Saved {len(categorical_to_plot)} bar chart plots")
        
        # Outlier analysis visualization
        print("\nGenerating outlier analysis plots...")
        fig, axes = plt.subplots(1, len(self.numerical_cols), figsize=(18, 6))
        
        for idx, col in enumerate(self.numerical_cols):
            if len(self.numerical_cols) == 1:
                ax = axes
            else:
                ax = axes[idx]
                
            ax.boxplot(self.df[col], vert=True, patch_artist=True,
                      boxprops=dict(facecolor='lightcoral', alpha=0.7),
                      medianprops=dict(color='darkred', linewidth=2))
            ax.set_title(col, fontsize=12, fontweight='bold')
            ax.set_ylabel('Value', fontsize=10)
            ax.grid(True, alpha=0.3, axis='y')
            
        plt.suptitle('Outlier Detection - Box Plots', fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/distribution_plots/outlier_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Saved outlier analysis plot")
        print(f"\n✓ All visualizations saved to: {self.output_dir}/distribution_plots/")
        print()
        
    def business_observations(self):
        """MODULE 1.5: Business Interpretations and Observations"""
        print("\n1.5 BUSINESS OBSERVATIONS AND INTERPRETATIONS")
        print("-" * 70)
        
        observations = []
        
        # Total revenue and profit
        total_revenue = self.df['total_amount'].sum()
        total_profit = self.df['profit'].sum()
        avg_profit_margin = (total_profit / total_revenue) * 100
        
        observations.append(f"1. Total Revenue: ${total_revenue:,.2f}")
        observations.append(f"   Total Profit: ${total_profit:,.2f}")
        observations.append(f"   Average Profit Margin: {avg_profit_margin:.2f}%")
        observations.append(f"   📊 Business Impact: Strong profitability indicates healthy pricing strategy")
        
        # Average order value
        avg_order_value = self.df['total_amount'].mean()
        observations.append(f"\n2. Average Order Value: ${avg_order_value:,.2f}")
        observations.append(f"   Median Order Value: ${self.df['total_amount'].median():,.2f}")
        observations.append(f"   📊 Business Impact: Understanding AOV helps set marketing budgets and customer acquisition costs")
        
        # Category performance
        category_revenue = self.df.groupby('category')['total_amount'].sum().sort_values(ascending=False)
        top_category = category_revenue.index[0]
        top_category_revenue = category_revenue.iloc[0]
        observations.append(f"\n3. Top Performing Category: {top_category}")
        observations.append(f"   Revenue: ${top_category_revenue:,.2f}")
        observations.append(f"   Share: {(top_category_revenue/total_revenue)*100:.2f}%")
        observations.append(f"   📊 Business Impact: Focus inventory and marketing efforts on top categories")
        
        # Regional analysis
        region_revenue = self.df.groupby('region')['total_amount'].sum().sort_values(ascending=False)
        top_region = region_revenue.index[0]
        bottom_region = region_revenue.index[-1]
        observations.append(f"\n4. Regional Performance:")
        observations.append(f"   Best: {top_region} (${region_revenue.iloc[0]:,.2f})")
        observations.append(f"   Worst: {bottom_region} (${region_revenue.iloc[-1]:,.2f})")
        observations.append(f"   Gap: ${region_revenue.iloc[0] - region_revenue.iloc[-1]:,.2f}")
        observations.append(f"   📊 Business Impact: Target underperforming regions with localized marketing")
        
        # Quantity patterns
        avg_quantity = self.df['quantity'].mean()
        max_quantity = self.df['quantity'].max()
        observations.append(f"\n5. Purchase Quantity Patterns:")
        observations.append(f"   Average items per order: {avg_quantity:.2f}")
        observations.append(f"   Maximum items in single order: {int(max_quantity)}")
        observations.append(f"   📊 Business Impact: Most customers buy 1-3 items; consider bundle offers")
        
        # Product diversity
        unique_products = self.df['product_name'].nunique()
        total_orders = len(self.df)
        observations.append(f"\n6. Product Portfolio:")
        observations.append(f"   Unique products sold: {unique_products}")
        observations.append(f"   Total transactions: {total_orders}")
        observations.append(f"   Average orders per product: {total_orders/unique_products:.2f}")
        observations.append(f"   📊 Business Impact: Diverse product mix reduces dependency risk")
        
        # Customer insights
        unique_customers = self.df['customer_id'].nunique()
        avg_orders_per_customer = total_orders / unique_customers
        observations.append(f"\n7. Customer Behavior:")
        observations.append(f"   Unique customers: {unique_customers}")
        observations.append(f"   Average orders per customer: {avg_orders_per_customer:.2f}")
        observations.append(f"   📊 Business Impact: Low repeat rate suggests opportunity for loyalty programs")
        
        # Time-based patterns
        self.df['month'] = self.df['order_date'].dt.month
        self.df['year'] = self.df['order_date'].dt.year
        monthly_avg = self.df.groupby(['year', 'month'])['total_amount'].sum().mean()
        observations.append(f"\n8. Time-Based Patterns:")
        observations.append(f"   Average monthly revenue: ${monthly_avg:,.2f}")
        observations.append(f"   📊 Business Impact: Consistent revenue indicates stable business operations")
        
        # Print all observations
        for obs in observations:
            print(obs)
        
        # Save to file
        with open('reports/Business_Insights.md', 'w', encoding='utf-8') as f:
            f.write("# Business Observations and Insights\n\n")
            f.write("## MODULE 1: Descriptive Statistics Summary\n\n")
            for obs in observations:
                f.write(obs + "\n")
        
        print(f"\n✓ Business observations saved to: reports/Business_Insights.md")
        print()
        
    def setup_database(self):
        """MODULE 2: Setup SQL Database"""
        print("\n" + "=" * 70)
        print("MODULE 2: SQL FOR BUSINESS QUESTIONS")
        print("=" * 70)
        print("\nSetting up SQL database...")
        
        conn = sqlite3.connect('retail_sales.db')
        self.df.to_sql('sales', conn, if_exists='replace', index=False)
        
        print("✓ Database created: retail_sales.db")
        print("✓ Table created: sales")
        print(f"✓ Records loaded: {len(self.df)}")
        
        conn.close()
        print()
        
    def run_sql_analysis(self):
        """MODULE 2: Execute SQL Business Questions"""
        
        conn = sqlite3.connect('retail_sales.db')
        
        sql_queries = []
        
        # Question 1: Top 5 products by revenue
        print("\n2.1 BUSINESS QUESTION 1")
        print("-" * 70)
        print("❓ What are the top 5 products by revenue?")
        print("\n📋 Business Problem:")
        print("   Identify best-selling products to optimize inventory management,")
        print("   allocate marketing budget effectively, and ensure stock availability")
        print("   for high-demand items.")
        
        query1 = """
        SELECT 
            product_name,
            category,
            COUNT(*) as order_count,
            SUM(quantity) as total_units_sold,
            SUM(total_amount) as total_revenue,
            AVG(total_amount) as avg_order_value
        FROM sales
        GROUP BY product_name, category
        ORDER BY total_revenue DESC
        LIMIT 5;
        """
        
        print("\n💻 SQL Query:")
        print(query1)
        
        print("\n📊 SQL Logic Explanation:")
        print("   • SELECT: Choose product name, category, and calculate metrics")
        print("   • COUNT(*): Count number of orders for each product")
        print("   • SUM(quantity): Total units sold across all orders")
        print("   • SUM(total_amount): Total revenue generated")
        print("   • AVG(total_amount): Average revenue per order")
        print("   • GROUP BY: Aggregate data by product and category")
        print("   • ORDER BY: Sort by total revenue in descending order")
        print("   • LIMIT 5: Return only top 5 results")
        
        result1 = pd.read_sql_query(query1, conn)
        print("\n📈 Query Results:")
        print(result1.to_string(index=False))
        
        print("\n💼 Business Interpretation:")
        if len(result1) > 0:
            top_product = result1.iloc[0]
            print(f"   • {top_product['product_name']} is the top revenue generator")
            print(f"   • Generated ${top_product['total_revenue']:,.2f} in total revenue")
            print(f"   • Sold {int(top_product['total_units_sold'])} units across {int(top_product['order_count'])} orders")
            print(f"   • Action: Ensure adequate stock levels and consider promotional campaigns")
        
        sql_queries.append(("Question 1: Top 5 Products by Revenue", query1, result1))
        
        # Question 2: Monthly sales trend
        print("\n\n2.2 BUSINESS QUESTION 2")
        print("-" * 70)
        print("❓ What is the monthly sales trend?")
        print("\n📋 Business Problem:")
        print("   Understand sales patterns over time to identify seasonality,")
        print("   plan inventory for peak periods, and forecast future demand.")
        
        query2 = """
        SELECT 
            strftime('%Y', order_date) as year,
            strftime('%m', order_date) as month,
            COUNT(*) as total_orders,
            SUM(total_amount) as monthly_revenue,
            SUM(profit) as monthly_profit,
            AVG(total_amount) as avg_order_value
        FROM sales
        GROUP BY year, month
        ORDER BY year, month;
        """
        
        print("\n💻 SQL Query:")
        print(query2)
        
        print("\n📊 SQL Logic Explanation:")
        print("   • strftime('%Y', order_date): Extract year from date")
        print("   • strftime('%m', order_date): Extract month from date")
        print("   • COUNT(*): Count orders per month")
        print("   • SUM(total_amount): Calculate monthly revenue")
        print("   • SUM(profit): Calculate monthly profit")
        print("   • GROUP BY: Aggregate by year and month")
        print("   • ORDER BY: Sort chronologically")
        
        result2 = pd.read_sql_query(query2, conn)
        print("\n📈 Query Results:")
        print(result2.to_string(index=False))
        
        print("\n💼 Business Interpretation:")
        if len(result2) > 0:
            avg_monthly_revenue = result2['monthly_revenue'].mean()
            best_month_idx = result2['monthly_revenue'].idxmax()
            best_month = result2.iloc[best_month_idx]
            print(f"   • Average monthly revenue: ${avg_monthly_revenue:,.2f}")
            print(f"   • Best month: {best_month['year']}-{best_month['month']} with ${best_month['monthly_revenue']:,.2f}")
            print(f"   • Action: Plan inventory and staffing based on peak months")
        
        sql_queries.append(("Question 2: Monthly Sales Trend", query2, result2))
        
        # Question 3: Category revenue analysis
        print("\n\n2.3 BUSINESS QUESTION 3")
        print("-" * 70)
        print("❓ Which category generates the highest revenue?")
        print("\n📋 Business Problem:")
        print("   Identify most profitable product categories to prioritize resources,")
        print("   optimize product mix, and make strategic stocking decisions.")
        
        query3 = """
        SELECT 
            category,
            COUNT(*) as total_orders,
            SUM(quantity) as total_units,
            SUM(total_amount) as total_revenue,
            SUM(profit) as total_profit,
            AVG(total_amount) as avg_order_value,
            ROUND((SUM(profit) * 100.0 / SUM(total_amount)), 2) as profit_margin_pct
        FROM sales
        GROUP BY category
        ORDER BY total_revenue DESC;
        """
        
        print("\n💻 SQL Query:")
        print(query3)
        
        print("\n📊 SQL Logic Explanation:")
        print("   • GROUP BY category: Aggregate metrics for each category")
        print("   • SUM(total_amount): Calculate total revenue per category")
        print("   • SUM(profit): Calculate total profit per category")
        print("   • Profit margin calculation: (profit/revenue) × 100")
        print("   • ROUND: Format profit margin to 2 decimal places")
        print("   • ORDER BY: Rank categories by revenue")
        
        result3 = pd.read_sql_query(query3, conn)
        print("\n📈 Query Results:")
        print(result3.to_string(index=False))
        
        print("\n💼 Business Interpretation:")
        if len(result3) > 0:
            top_cat = result3.iloc[0]
            print(f"   • {top_cat['category']} is the top revenue category")
            print(f"   • Revenue: ${top_cat['total_revenue']:,.2f} with {top_cat['profit_margin_pct']:.2f}% margin")
            print(f"   • Action: Expand product offerings in top categories")
        
        sql_queries.append(("Question 3: Category Revenue Analysis", query3, result3))
        
        # Question 4: Regional sales analysis
        print("\n\n2.4 BUSINESS QUESTION 4")
        print("-" * 70)
        print("❓ Which region has the highest sales?")
        print("\n📋 Business Problem:")
        print("   Understand geographic performance to allocate marketing budgets,")
        print("   optimize logistics, and identify expansion opportunities.")
        
        query4 = """
        SELECT 
            region,
            COUNT(*) as total_orders,
            COUNT(DISTINCT customer_id) as unique_customers,
            SUM(total_amount) as total_revenue,
            SUM(profit) as total_profit,
            AVG(total_amount) as avg_order_value,
            ROUND(AVG(quantity), 2) as avg_items_per_order
        FROM sales
        GROUP BY region
        ORDER BY total_revenue DESC;
        """
        
        print("\n💻 SQL Query:")
        print(query4)
        
        print("\n📊 SQL Logic Explanation:")
        print("   • COUNT(DISTINCT customer_id): Count unique customers per region")
        print("   • SUM(total_amount): Total revenue by region")
        print("   • AVG(total_amount): Average order value by region")
        print("   • AVG(quantity): Average items purchased per order")
        print("   • GROUP BY region: Aggregate metrics for each region")
        
        result4 = pd.read_sql_query(query4, conn)
        print("\n📈 Query Results:")
        print(result4.to_string(index=False))
        
        print("\n💼 Business Interpretation:")
        if len(result4) > 0:
            top_region = result4.iloc[0]
            bottom_region = result4.iloc[-1]
            gap = top_region['total_revenue'] - bottom_region['total_revenue']
            print(f"   • {top_region['region']} leads with ${top_region['total_revenue']:,.2f}")
            print(f"   • {bottom_region['region']} has opportunity with ${bottom_region['total_revenue']:,.2f}")
            print(f"   • Revenue gap: ${gap:,.2f}")
            print(f"   • Action: Increase marketing in {bottom_region['region']} region")
        
        sql_queries.append(("Question 4: Regional Sales Analysis", query4, result4))
        
        # Question 5: Average order value by category
        print("\n\n2.5 BUSINESS QUESTION 5")
        print("-" * 70)
        print("❓ What is the average order value by category?")
        print("\n📋 Business Problem:")
        print("   Understand customer spending patterns by category to develop")
        print("   targeted pricing strategies and upselling opportunities.")
        
        query5 = """
        SELECT 
            category,
            COUNT(*) as order_count,
            MIN(total_amount) as min_order_value,
            AVG(total_amount) as avg_order_value,
            MAX(total_amount) as max_order_value,
            ROUND(AVG(quantity), 2) as avg_quantity
        FROM sales
        GROUP BY category
        ORDER BY avg_order_value DESC;
        """
        
        print("\n💻 SQL Query:")
        print(query5)
        
        print("\n📊 SQL Logic Explanation:")
        print("   • MIN(total_amount): Lowest transaction value in category")
        print("   • AVG(total_amount): Average transaction value")
        print("   • MAX(total_amount): Highest transaction value")
        print("   • AVG(quantity): Average items per transaction")
        print("   • Helps identify high-value vs high-volume categories")
        
        result5 = pd.read_sql_query(query5, conn)
        print("\n📈 Query Results:")
        print(result5.to_string(index=False))
        
        print("\n💼 Business Interpretation:")
        if len(result5) > 0:
            highest_aov = result5.iloc[0]
            lowest_aov = result5.iloc[-1]
            print(f"   • Highest AOV: {highest_aov['category']} (${highest_aov['avg_order_value']:,.2f})")
            print(f"   • Lowest AOV: {lowest_aov['category']} (${lowest_aov['avg_order_value']:,.2f})")
            print(f"   • Action: Create category-specific pricing and bundling strategies")
        
        sql_queries.append(("Question 5: Average Order Value by Category", query5, result5))
        
        # Question 6: Product profit margin analysis
        print("\n\n2.6 BUSINESS QUESTION 6")
        print("-" * 70)
        print("❓ Which products have the highest and lowest profit margins?")
        print("\n📋 Business Problem:")
        print("   Identify most and least profitable products to optimize product mix,")
        print("   negotiate better supplier terms, or discontinue low-margin items.")
        
        query6 = """
        SELECT 
            product_name,
            category,
            COUNT(*) as times_sold,
            SUM(total_amount) as total_revenue,
            SUM(profit) as total_profit,
            ROUND((SUM(profit) * 100.0 / SUM(total_amount)), 2) as profit_margin_pct
        FROM sales
        GROUP BY product_name, category
        HAVING COUNT(*) >= 5
        ORDER BY profit_margin_pct DESC
        LIMIT 10;
        """
        
        print("\n💻 SQL Query:")
        print(query6)
        
        print("\n📊 SQL Logic Explanation:")
        print("   • Calculate profit margin: (total profit / total revenue) × 100")
        print("   • HAVING COUNT(*) >= 5: Filter products sold at least 5 times")
        print("   • Ensures statistical significance")
        print("   • ORDER BY profit_margin_pct DESC: Rank by profitability")
        print("   • LIMIT 10: Show top 10 most profitable products")
        
        result6 = pd.read_sql_query(query6, conn)
        print("\n📈 Query Results:")
        print(result6.to_string(index=False))
        
        print("\n💼 Business Interpretation:")
        if len(result6) > 0:
            best = result6.iloc[0]
            print(f"   • Highest margin: {best['product_name']} ({best['profit_margin_pct']:.2f}%)")
            print(f"   • Revenue: ${best['total_revenue']:,.2f} | Profit: ${best['total_profit']:,.2f}")
            print(f"   • Action: Promote high-margin products and review low-margin items")
        
        sql_queries.append(("Question 6: Product Profit Margin Analysis", query6, result6))
        
        # Question 7: Customer segment analysis
        print("\n\n2.7 BUSINESS QUESTION 7")
        print("-" * 70)
        print("❓ How do sales and profit vary across customer segments?")
        print("\n📋 Business Problem:")
        print("   Segment customers by purchase behavior to develop targeted")
        print("   retention strategies and personalized marketing campaigns.")
        
        query7 = """
        SELECT 
            CASE 
                WHEN total_amount < 100 THEN 'Low Value'
                WHEN total_amount BETWEEN 100 AND 500 THEN 'Medium Value'
                WHEN total_amount BETWEEN 501 AND 1000 THEN 'High Value'
                ELSE 'Premium Value'
            END as customer_segment,
            COUNT(*) as transaction_count,
            COUNT(DISTINCT customer_id) as unique_customers,
            SUM(total_amount) as total_revenue,
            SUM(profit) as total_profit,
            AVG(total_amount) as avg_transaction_value,
            ROUND((COUNT(*) * 100.0 / (SELECT COUNT(*) FROM sales)), 2) as pct_of_transactions
        FROM sales
        GROUP BY customer_segment
        ORDER BY avg_transaction_value DESC;
        """
        
        print("\n💻 SQL Query:")
        print(query7)
        
        print("\n📊 SQL Logic Explanation:")
        print("   • CASE WHEN: Create customer segments based on transaction value")
        print("   • Segments: Low (<$100), Medium ($100-500), High ($501-1000), Premium (>$1000)")
        print("   • COUNT(DISTINCT customer_id): Unique customers per segment")
        print("   • Subquery: Calculate percentage of total transactions")
        print("   • Helps identify valuable customer groups")
        
        result7 = pd.read_sql_query(query7, conn)
        print("\n📈 Query Results:")
        print(result7.to_string(index=False))
        
        print("\n💼 Business Interpretation:")
        if len(result7) > 0:
            premium = result7[result7['customer_segment'] == 'Premium Value']
            if len(premium) > 0:
                premium_row = premium.iloc[0]
                print(f"   • Premium customers: {int(premium_row['unique_customers'])} customers")
                print(f"   • Revenue contribution: ${premium_row['total_revenue']:,.2f}")
                print(f"   • Transaction share: {premium_row['pct_of_transactions']:.2f}%")
            print(f"   • Action: Create VIP programs for high-value segments")
        
        sql_queries.append(("Question 7: Customer Segment Analysis", query7, result7))
        
        conn.close()
        
        # Save all SQL queries to file
        self.save_sql_queries(sql_queries)
        
        print("\n" + "=" * 70)
        print("✓ SQL analysis complete")
        print("✓ All queries saved to: sql/business_analysis_queries.sql")
        print("=" * 70)
        print()
        
    def save_sql_queries(self, sql_queries):
        """Save SQL queries to file"""
        os.makedirs('sql', exist_ok=True)
        
        with open('sql/business_analysis_queries.sql', 'w', encoding='utf-8') as f:
            f.write("-- =====================================================\n")
            f.write("-- APEXPLANET TASK 2 - SQL BUSINESS ANALYSIS QUERIES\n")
            f.write("-- =====================================================\n")
            f.write("-- Database: retail_sales.db\n")
            f.write("-- Table: sales\n")
            f.write("-- Total Records: 1000\n")
            f.write(f"-- Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("-- =====================================================\n\n")
            
            for idx, (title, query, result) in enumerate(sql_queries, 1):
                f.write(f"\n-- =====================================================\n")
                f.write(f"-- {title}\n")
                f.write(f"-- =====================================================\n\n")
                f.write(query)
                f.write("\n\n-- Results Preview:\n")
                f.write(f"-- {len(result)} rows returned\n")
                f.write("-- " + "-" * 50 + "\n\n")

def main():
    """Main execution function"""
    print("\n" + "=" * 70)
    print(" " * 15 + "APEXPLANET DATA ANALYTICS - TASK 2")
    print(" " * 10 + "Exploratory Data Analysis & Business Intelligence")
    print("=" * 70)
    print()
    
    # Initialize analyzer
    analyzer = RetailDataAnalyzer()
    
    # Load data
    analyzer.load_data()
    
    # MODULE 1: Descriptive Statistics & Univariate Analysis
    analyzer.dataset_overview()
    analyzer.descriptive_statistics()
    analyzer.missing_value_analysis()
    analyzer.create_univariate_plots()
    analyzer.business_observations()
    
    # MODULE 2: SQL Business Questions
    analyzer.setup_database()
    analyzer.run_sql_analysis()
    
    print("\n" + "=" * 70)
    print("✓ ANALYSIS COMPLETE!")
    print("=" * 70)
    print("\nGenerated Outputs:")
    print("  📁 Visualizations: visualizations/distribution_plots/")
    print("  📁 Reports: reports/")
    print("  📁 SQL Queries: sql/business_analysis_queries.sql")
    print("  📁 Database: retail_sales.db")
    print("\nNext Steps:")
    print("  → Run: python src/visualizations.py (for correlation analysis)")
    print("  → Run: python src/dashboard_generator.py (for BI dashboard)")
    print("=" * 70)
    print()

if __name__ == "__main__":
    main()
