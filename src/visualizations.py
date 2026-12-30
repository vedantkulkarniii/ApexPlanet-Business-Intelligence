"""
ApexPlanet Task 2 - Visualization Module
MODULE 3: Multivariate Analysis & Correlation
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os
import warnings
warnings.filterwarnings('ignore')

# Set style for visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10

class CorrelationAnalyzer:
    """Class for correlation and multivariate analysis"""
    
    def __init__(self, data_path='data/processed/retail_sales_cleaned.csv'):
        """Initialize analyzer with dataset"""
        self.data_path = data_path
        self.df = None
        self.numerical_cols = []
        self.output_dir = 'visualizations'
        
        # Create output directories
        os.makedirs(f'{self.output_dir}/correlation_analysis', exist_ok=True)
        os.makedirs(f'{self.output_dir}/business_insights', exist_ok=True)
        os.makedirs('reports', exist_ok=True)
        
    def load_data(self):
        """Load and prepare dataset"""
        print("=" * 70)
        print("MODULE 3: MULTIVARIATE ANALYSIS & CORRELATION")
        print("=" * 70)
        print("\nLoading dataset...")
        
        self.df = pd.read_csv(self.data_path)
        self.df['order_date'] = pd.to_datetime(self.df['order_date'])
        
        # Identify numerical columns
        self.numerical_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        
        print(f"✓ Dataset loaded: {len(self.df)} records")
        print(f"✓ Numerical columns identified: {len(self.numerical_cols)}")
        print()
        
    def correlation_matrix_analysis(self):
        """3.1: Correlation Matrix and Heatmap"""
        print("\n3.1 CORRELATION MATRIX ANALYSIS")
        print("-" * 70)
        
        # Calculate correlation matrix
        correlation_matrix = self.df[self.numerical_cols].corr()
        
        print("Correlation Matrix:")
        print("=" * 70)
        print(correlation_matrix.to_string())
        print()
        
        # Create correlation heatmap
        fig, ax = plt.subplots(figsize=(12, 10))
        
        # Create heatmap with annotations
        mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
        sns.heatmap(correlation_matrix, 
                   mask=mask,
                   annot=True, 
                   fmt='.3f',
                   cmap='RdYlGn',
                   center=0,
                   square=True,
                   linewidths=1,
                   cbar_kws={"shrink": 0.8},
                   vmin=-1, 
                   vmax=1,
                   ax=ax)
        
        plt.title('Correlation Matrix - Numerical Variables\n', 
                 fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('')
        plt.ylabel('')
        plt.xticks(rotation=45, ha='right')
        plt.yticks(rotation=0)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/correlation_analysis/correlation_heatmap.png', 
                   dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Correlation heatmap saved")
        
        # Identify strong correlations
        print("\nStrong Correlations (|r| > 0.5):")
        print("-" * 70)
        
        strong_corr = []
        for i in range(len(correlation_matrix.columns)):
            for j in range(i+1, len(correlation_matrix.columns)):
                corr_value = correlation_matrix.iloc[i, j]
                if abs(corr_value) > 0.5:
                    var1 = correlation_matrix.columns[i]
                    var2 = correlation_matrix.columns[j]
                    strong_corr.append((var1, var2, corr_value))
                    
                    if corr_value > 0:
                        relationship = "Positive"
                        interpretation = "increase together"
                    else:
                        relationship = "Negative"
                        interpretation = "move in opposite directions"
                    
                    print(f"\n{var1} ↔ {var2}")
                    print(f"  Correlation: {corr_value:.3f} ({relationship})")
                    print(f"  Interpretation: Variables {interpretation}")
        
        if not strong_corr:
            print("No strong correlations found (|r| > 0.5)")
            print("This suggests variables are relatively independent")
        
        print()
        
    def scatter_plot_analysis(self):
        """3.2: Scatter Plots for Key Relationships"""
        print("\n3.2 SCATTER PLOT ANALYSIS")
        print("-" * 70)
        print("Creating scatter plots for key variable relationships...")
        
        # Key relationships to visualize
        relationships = [
            ('quantity', 'total_amount', 'Quantity vs Total Amount'),
            ('unit_price', 'total_amount', 'Unit Price vs Total Amount'),
            ('total_amount', 'profit', 'Total Amount vs Profit'),
            ('unit_price', 'profit', 'Unit Price vs Profit')
        ]
        
        for x_var, y_var, title in relationships:
            if x_var in self.df.columns and y_var in self.df.columns:
                fig, ax = plt.subplots(figsize=(12, 8))
                
                # Create scatter plot with color by category
                categories = self.df['category'].unique()
                colors = sns.color_palette("husl", len(categories))
                
                for idx, category in enumerate(categories):
                    mask = self.df['category'] == category
                    ax.scatter(self.df.loc[mask, x_var], 
                             self.df.loc[mask, y_var],
                             alpha=0.6,
                             s=50,
                             c=[colors[idx]],
                             label=category,
                             edgecolors='black',
                             linewidth=0.5)
                
                # Add regression line
                z = np.polyfit(self.df[x_var], self.df[y_var], 1)
                p = np.poly1d(z)
                x_line = np.linspace(self.df[x_var].min(), self.df[x_var].max(), 100)
                ax.plot(x_line, p(x_line), "r--", linewidth=2, alpha=0.8, label='Trend Line')
                
                # Calculate correlation
                corr = self.df[x_var].corr(self.df[y_var])
                
                ax.set_xlabel(x_var.replace('_', ' ').title(), fontsize=12, fontweight='bold')
                ax.set_ylabel(y_var.replace('_', ' ').title(), fontsize=12, fontweight='bold')
                ax.set_title(f'{title}\nCorrelation: {corr:.3f}', 
                           fontsize=14, fontweight='bold', pad=20)
                ax.legend(loc='best', framealpha=0.9)
                ax.grid(True, alpha=0.3)
                
                plt.tight_layout()
                filename = f"{x_var}_vs_{y_var}_scatter.png"
                plt.savefig(f'{self.output_dir}/correlation_analysis/{filename}', 
                          dpi=300, bbox_inches='tight')
                plt.close()
                
                print(f"  ✓ {title} (r = {corr:.3f})")
        
        print("\n✓ All scatter plots generated")
        print()
        
    def pairplot_analysis(self):
        """3.3: Pairplot for Multiple Variable Relationships"""
        print("\n3.3 PAIRPLOT ANALYSIS")
        print("-" * 70)
        print("Generating pairplot for key numerical variables...")
        
        # Select key variables for pairplot (avoid too many variables)
        key_vars = ['quantity', 'unit_price', 'total_amount', 'profit']
        
        # Create pairplot
        pairplot_df = self.df[key_vars + ['category']].copy()
        
        g = sns.pairplot(pairplot_df, 
                        hue='category',
                        palette='husl',
                        diag_kind='kde',
                        plot_kws={'alpha': 0.6, 's': 30, 'edgecolor': 'black', 'linewidth': 0.5},
                        diag_kws={'alpha': 0.7, 'linewidth': 2})
        
        g.fig.suptitle('Pairplot - Key Numerical Variables by Category', 
                      fontsize=16, fontweight='bold', y=1.01)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/correlation_analysis/pairplot_analysis.png', 
                   dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Pairplot saved")
        print()
        
    def category_analysis(self):
        """3.4: Relationship Analysis by Category"""
        print("\n3.4 CATEGORY-WISE RELATIONSHIP ANALYSIS")
        print("-" * 70)
        print("Analyzing relationships across product categories...")
        
        # Average metrics by category
        category_stats = self.df.groupby('category').agg({
            'quantity': 'mean',
            'unit_price': 'mean',
            'total_amount': ['mean', 'sum'],
            'profit': ['mean', 'sum']
        }).round(2)
        
        print("\nCategory Statistics:")
        print("=" * 70)
        print(category_stats.to_string())
        print()
        
        # Visualize category performance
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # 1. Average Order Value by Category
        category_aov = self.df.groupby('category')['total_amount'].mean().sort_values(ascending=True)
        axes[0, 0].barh(category_aov.index, category_aov.values, color='steelblue', edgecolor='black')
        axes[0, 0].set_xlabel('Average Order Value ($)', fontsize=11, fontweight='bold')
        axes[0, 0].set_title('Average Order Value by Category', fontsize=12, fontweight='bold')
        axes[0, 0].grid(True, alpha=0.3, axis='x')
        
        # Add value labels
        for i, v in enumerate(category_aov.values):
            axes[0, 0].text(v, i, f' ${v:.2f}', va='center', fontsize=10, fontweight='bold')
        
        # 2. Total Revenue by Category
        category_revenue = self.df.groupby('category')['total_amount'].sum().sort_values(ascending=True)
        axes[0, 1].barh(category_revenue.index, category_revenue.values, color='seagreen', edgecolor='black')
        axes[0, 1].set_xlabel('Total Revenue ($)', fontsize=11, fontweight='bold')
        axes[0, 1].set_title('Total Revenue by Category', fontsize=12, fontweight='bold')
        axes[0, 1].grid(True, alpha=0.3, axis='x')
        
        # Add value labels
        for i, v in enumerate(category_revenue.values):
            axes[0, 1].text(v, i, f' ${v:,.0f}', va='center', fontsize=10, fontweight='bold')
        
        # 3. Average Profit by Category
        category_profit = self.df.groupby('category')['profit'].mean().sort_values(ascending=True)
        axes[1, 0].barh(category_profit.index, category_profit.values, color='coral', edgecolor='black')
        axes[1, 0].set_xlabel('Average Profit ($)', fontsize=11, fontweight='bold')
        axes[1, 0].set_title('Average Profit by Category', fontsize=12, fontweight='bold')
        axes[1, 0].grid(True, alpha=0.3, axis='x')
        
        # Add value labels
        for i, v in enumerate(category_profit.values):
            axes[1, 0].text(v, i, f' ${v:.2f}', va='center', fontsize=10, fontweight='bold')
        
        # 4. Profit Margin by Category
        category_margin = (self.df.groupby('category')['profit'].sum() / 
                          self.df.groupby('category')['total_amount'].sum() * 100).sort_values(ascending=True)
        axes[1, 1].barh(category_margin.index, category_margin.values, color='gold', edgecolor='black')
        axes[1, 1].set_xlabel('Profit Margin (%)', fontsize=11, fontweight='bold')
        axes[1, 1].set_title('Profit Margin by Category', fontsize=12, fontweight='bold')
        axes[1, 1].grid(True, alpha=0.3, axis='x')
        
        # Add value labels
        for i, v in enumerate(category_margin.values):
            axes[1, 1].text(v, i, f' {v:.2f}%', va='center', fontsize=10, fontweight='bold')
        
        plt.suptitle('Category Performance Analysis', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/business_insights/category_performance.png', 
                   dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Category performance analysis saved")
        print()
        
    def regional_analysis(self):
        """3.5: Relationship Analysis by Region"""
        print("\n3.5 REGIONAL RELATIONSHIP ANALYSIS")
        print("-" * 70)
        print("Analyzing relationships across regions...")
        
        # Regional statistics
        regional_stats = self.df.groupby('region').agg({
            'order_id': 'count',
            'total_amount': ['mean', 'sum'],
            'profit': ['mean', 'sum'],
            'quantity': 'mean'
        }).round(2)
        
        regional_stats.columns = ['Orders', 'Avg_Order_Value', 'Total_Revenue', 
                                 'Avg_Profit', 'Total_Profit', 'Avg_Quantity']
        
        print("\nRegional Statistics:")
        print("=" * 70)
        print(regional_stats.to_string())
        print()
        
        # Visualize regional performance
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        regions = self.df['region'].unique()
        colors = sns.color_palette("Set2", len(regions))
        
        # 1. Orders by Region
        region_orders = self.df['region'].value_counts()
        axes[0, 0].bar(region_orders.index, region_orders.values, color=colors, edgecolor='black')
        axes[0, 0].set_ylabel('Number of Orders', fontsize=11, fontweight='bold')
        axes[0, 0].set_title('Orders by Region', fontsize=12, fontweight='bold')
        axes[0, 0].grid(True, alpha=0.3, axis='y')
        
        for i, v in enumerate(region_orders.values):
            axes[0, 0].text(i, v, f'{v}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        # 2. Revenue by Region
        region_revenue = self.df.groupby('region')['total_amount'].sum()
        axes[0, 1].bar(region_revenue.index, region_revenue.values, color=colors, edgecolor='black')
        axes[0, 1].set_ylabel('Total Revenue ($)', fontsize=11, fontweight='bold')
        axes[0, 1].set_title('Revenue by Region', fontsize=12, fontweight='bold')
        axes[0, 1].grid(True, alpha=0.3, axis='y')
        
        for i, (region, v) in enumerate(region_revenue.items()):
            axes[0, 1].text(i, v, f'${v:,.0f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        # 3. Category preference by region (stacked bar)
        region_category = pd.crosstab(self.df['region'], self.df['category'])
        region_category.plot(kind='bar', stacked=True, ax=axes[1, 0], 
                           colormap='tab10', edgecolor='black')
        axes[1, 0].set_ylabel('Number of Orders', fontsize=11, fontweight='bold')
        axes[1, 0].set_xlabel('Region', fontsize=11, fontweight='bold')
        axes[1, 0].set_title('Category Distribution by Region', fontsize=12, fontweight='bold')
        axes[1, 0].legend(title='Category', bbox_to_anchor=(1.05, 1), loc='upper left')
        axes[1, 0].grid(True, alpha=0.3, axis='y')
        plt.setp(axes[1, 0].xaxis.get_majorticklabels(), rotation=45)
        
        # 4. Average Order Value by Region
        region_aov = self.df.groupby('region')['total_amount'].mean()
        axes[1, 1].bar(region_aov.index, region_aov.values, color=colors, edgecolor='black')
        axes[1, 1].set_ylabel('Average Order Value ($)', fontsize=11, fontweight='bold')
        axes[1, 1].set_title('Average Order Value by Region', fontsize=12, fontweight='bold')
        axes[1, 1].grid(True, alpha=0.3, axis='y')
        
        for i, (region, v) in enumerate(region_aov.items()):
            axes[1, 1].text(i, v, f'${v:.2f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        plt.suptitle('Regional Performance Analysis', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/business_insights/regional_performance.png', 
                   dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Regional performance analysis saved")
        print()
        
    def time_series_analysis(self):
        """3.6: Time-based Relationship Analysis"""
        print("\n3.6 TIME-BASED RELATIONSHIP ANALYSIS")
        print("-" * 70)
        print("Analyzing trends over time...")
        
        # Prepare time-based data
        self.df['year_month'] = self.df['order_date'].dt.to_period('M')
        
        monthly_data = self.df.groupby('year_month').agg({
            'order_id': 'count',
            'total_amount': 'sum',
            'profit': 'sum',
            'quantity': 'sum'
        }).reset_index()
        
        monthly_data['year_month_str'] = monthly_data['year_month'].astype(str)
        
        # Create time series visualization
        fig, axes = plt.subplots(3, 1, figsize=(16, 14))
        
        # 1. Monthly Revenue Trend
        axes[0].plot(range(len(monthly_data)), monthly_data['total_amount'], 
                    marker='o', linewidth=2, markersize=6, color='steelblue')
        axes[0].fill_between(range(len(monthly_data)), monthly_data['total_amount'], 
                            alpha=0.3, color='steelblue')
        axes[0].set_ylabel('Revenue ($)', fontsize=11, fontweight='bold')
        axes[0].set_title('Monthly Revenue Trend', fontsize=12, fontweight='bold')
        axes[0].grid(True, alpha=0.3)
        axes[0].set_xticks(range(len(monthly_data)))
        axes[0].set_xticklabels(monthly_data['year_month_str'], rotation=45, ha='right')
        
        # 2. Monthly Orders Trend
        axes[1].plot(range(len(monthly_data)), monthly_data['order_id'], 
                    marker='s', linewidth=2, markersize=6, color='seagreen')
        axes[1].fill_between(range(len(monthly_data)), monthly_data['order_id'], 
                            alpha=0.3, color='seagreen')
        axes[1].set_ylabel('Number of Orders', fontsize=11, fontweight='bold')
        axes[1].set_title('Monthly Orders Trend', fontsize=12, fontweight='bold')
        axes[1].grid(True, alpha=0.3)
        axes[1].set_xticks(range(len(monthly_data)))
        axes[1].set_xticklabels(monthly_data['year_month_str'], rotation=45, ha='right')
        
        # 3. Monthly Profit Trend
        axes[2].plot(range(len(monthly_data)), monthly_data['profit'], 
                    marker='^', linewidth=2, markersize=6, color='coral')
        axes[2].fill_between(range(len(monthly_data)), monthly_data['profit'], 
                            alpha=0.3, color='coral')
        axes[2].set_ylabel('Profit ($)', fontsize=11, fontweight='bold')
        axes[2].set_xlabel('Month', fontsize=11, fontweight='bold')
        axes[2].set_title('Monthly Profit Trend', fontsize=12, fontweight='bold')
        axes[2].grid(True, alpha=0.3)
        axes[2].set_xticks(range(len(monthly_data)))
        axes[2].set_xticklabels(monthly_data['year_month_str'], rotation=45, ha='right')
        
        plt.suptitle('Time Series Analysis', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/business_insights/time_series_analysis.png', 
                   dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Time series analysis saved")
        print()
        
    def generate_insights_report(self):
        """3.7: Generate Comprehensive Insights Report"""
        print("\n3.7 GENERATING INSIGHTS REPORT")
        print("-" * 70)
        
        insights = []
        
        # Correlation insights
        insights.append("# MODULE 3: MULTIVARIATE ANALYSIS & CORRELATION INSIGHTS\n")
        insights.append("## Generated: " + pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S') + "\n")
        insights.append("=" * 70 + "\n\n")
        
        # Correlation analysis insights
        insights.append("## 1. CORRELATION ANALYSIS INSIGHTS\n")
        insights.append("-" * 70 + "\n\n")
        
        corr_matrix = self.df[self.numerical_cols].corr()
        
        insights.append("### Key Findings:\n\n")
        
        # Quantity vs Total Amount
        qty_amount_corr = corr_matrix.loc['quantity', 'total_amount'] if 'quantity' in corr_matrix.index else 0
        insights.append(f"**1. Quantity ↔ Total Amount Correlation: {qty_amount_corr:.3f}**\n")
        insights.append("   - **Interpretation:** Strong positive correlation indicates that as customers\n")
        insights.append("     buy more items, the total transaction value increases proportionally.\n")
        insights.append("   - **Business Action:** Implement quantity discounts and bundle offers to\n")
        insights.append("     encourage bulk purchases and increase average order value.\n\n")
        
        # Total Amount vs Profit
        amount_profit_corr = corr_matrix.loc['total_amount', 'profit'] if 'total_amount' in corr_matrix.index else 0
        insights.append(f"**2. Total Amount ↔ Profit Correlation: {amount_profit_corr:.3f}**\n")
        insights.append("   - **Interpretation:** Strong positive correlation shows that higher revenue\n")
        insights.append("     transactions generate proportionally higher profits.\n")
        insights.append("   - **Business Action:** Focus on high-value customers and premium products\n")
        insights.append("     to maximize profitability.\n\n")
        
        # Category insights
        insights.append("\n## 2. CATEGORY PERFORMANCE INSIGHTS\n")
        insights.append("-" * 70 + "\n\n")
        
        category_revenue = self.df.groupby('category')['total_amount'].sum().sort_values(ascending=False)
        category_margin = (self.df.groupby('category')['profit'].sum() / 
                          self.df.groupby('category')['total_amount'].sum() * 100)
        
        top_category = category_revenue.index[0]
        top_revenue = category_revenue.iloc[0]
        
        insights.append(f"**Top Revenue Category:** {top_category}\n")
        insights.append(f"   - Total Revenue: ${top_revenue:,.2f}\n")
        insights.append(f"   - Market Share: {(top_revenue/category_revenue.sum()*100):.2f}%\n")
        insights.append(f"   - Profit Margin: {category_margin[top_category]:.2f}%\n\n")
        
        insights.append("**Category Recommendations:**\n")
        for idx, (cat, rev) in enumerate(category_revenue.head(3).items(), 1):
            margin = category_margin[cat]
            insights.append(f"{idx}. {cat}: ${rev:,.2f} revenue, {margin:.2f}% margin\n")
            if margin < 20:
                insights.append(f"   → Action: Review pricing strategy to improve margins\n")
            else:
                insights.append(f"   → Action: Expand product line and increase marketing investment\n")
        
        insights.append("\n")
        
        # Regional insights
        insights.append("\n## 3. REGIONAL PERFORMANCE INSIGHTS\n")
        insights.append("-" * 70 + "\n\n")
        
        regional_revenue = self.df.groupby('region')['total_amount'].sum().sort_values(ascending=False)
        regional_orders = self.df['region'].value_counts()
        
        insights.append("**Regional Performance Ranking:**\n\n")
        for idx, (region, rev) in enumerate(regional_revenue.items(), 1):
            orders = regional_orders[region]
            aov = rev / orders
            insights.append(f"{idx}. **{region}**\n")
            insights.append(f"   - Revenue: ${rev:,.2f}\n")
            insights.append(f"   - Orders: {orders}\n")
            insights.append(f"   - AOV: ${aov:.2f}\n\n")
        
        # Time-based insights
        insights.append("\n## 4. TIME-BASED INSIGHTS\n")
        insights.append("-" * 70 + "\n\n")
        
        monthly_revenue = self.df.groupby(self.df['order_date'].dt.to_period('M'))['total_amount'].sum()
        
        insights.append(f"**Overall Trend:** ")
        if len(monthly_revenue) > 1:
            trend_corr = np.corrcoef(range(len(monthly_revenue)), monthly_revenue.values)[0, 1]
            if trend_corr > 0.3:
                insights.append("Growing sales trend observed\n")
                insights.append("   → Action: Continue current strategies and scale operations\n\n")
            elif trend_corr < -0.3:
                insights.append("Declining sales trend observed\n")
                insights.append("   → Action: Review marketing effectiveness and competitive positioning\n\n")
            else:
                insights.append("Stable sales pattern\n")
                insights.append("   → Action: Implement growth initiatives and promotional campaigns\n\n")
        
        # Key takeaways
        insights.append("\n## 5. KEY ACTIONABLE INSIGHTS\n")
        insights.append("-" * 70 + "\n\n")
        
        insights.append("### Strategic Recommendations:\n\n")
        insights.append("1. **Product Strategy:**\n")
        insights.append(f"   - Focus on {top_category} category (highest revenue generator)\n")
        insights.append("   - Develop bundle offers combining high-margin products\n")
        insights.append("   - Phase out or reprice products with margins below 15%\n\n")
        
        insights.append("2. **Customer Strategy:**\n")
        insights.append("   - Implement loyalty programs for repeat customers\n")
        insights.append("   - Create tiered pricing for bulk purchases\n")
        insights.append("   - Develop targeted campaigns for high-value segments\n\n")
        
        insights.append("3. **Regional Strategy:**\n")
        best_region = regional_revenue.index[0]
        worst_region = regional_revenue.index[-1]
        insights.append(f"   - Replicate {best_region} region's success factors in other regions\n")
        insights.append(f"   - Increase marketing investment in {worst_region} region\n")
        insights.append("   - Optimize logistics and delivery for regional efficiency\n\n")
        
        insights.append("4. **Operational Strategy:**\n")
        insights.append("   - Optimize inventory based on category performance\n")
        insights.append("   - Implement dynamic pricing during peak demand periods\n")
        insights.append("   - Improve supply chain for high-velocity products\n\n")
        
        # Save report
        with open('reports/Correlation_Analysis_Report.md', 'w', encoding='utf-8') as f:
            f.writelines(insights)
        
        print("✓ Comprehensive insights report generated")
        print("✓ Saved to: reports/Correlation_Analysis_Report.md")
        print()

def main():
    """Main execution function"""
    print("\n" + "=" * 70)
    print(" " * 15 + "APEXPLANET DATA ANALYTICS - TASK 2")
    print(" " * 15 + "MODULE 3: Correlation Analysis")
    print("=" * 70)
    print()
    
    # Initialize analyzer
    analyzer = CorrelationAnalyzer()
    
    # Load data
    analyzer.load_data()
    
    # Execute correlation analysis
    analyzer.correlation_matrix_analysis()
    analyzer.scatter_plot_analysis()
    analyzer.pairplot_analysis()
    analyzer.category_analysis()
    analyzer.regional_analysis()
    analyzer.time_series_analysis()
    analyzer.generate_insights_report()
    
    print("\n" + "=" * 70)
    print("✓ CORRELATION ANALYSIS COMPLETE!")
    print("=" * 70)
    print("\nGenerated Outputs:")
    print("  📁 Correlation plots: visualizations/correlation_analysis/")
    print("  📁 Business insights: visualizations/business_insights/")
    print("  📁 Insights report: reports/Correlation_Analysis_Report.md")
    print("\nNext Steps:")
    print("  → Run: python src/dashboard_generator.py (for BI dashboard)")
    print("=" * 70)
    print()

if __name__ == "__main__":
    main()
