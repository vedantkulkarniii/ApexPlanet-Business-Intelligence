"""
ApexPlanet Task 2 - Dashboard Generator
MODULE 4: Static Business Intelligence Dashboard
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import seaborn as sns
from datetime import datetime
import os
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style("white")
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans']

class DashboardGenerator:
    """Generate professional BI dashboard"""
    
    def __init__(self, data_path='data/processed/retail_sales_cleaned.csv'):
        """Initialize dashboard generator"""
        self.data_path = data_path
        self.df = None
        self.output_dir = 'dashboard'
        
        # Create output directory
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Color scheme
        self.colors = {
            'primary': '#2E86AB',
            'secondary': '#A23B72',
            'accent': '#F18F01',
            'success': '#06A77D',
            'warning': '#D84315',
            'kpi_bg': '#F5F5F5',
            'text': '#2C3E50'
        }
        
    def load_data(self):
        """Load and prepare dataset"""
        print("=" * 70)
        print("MODULE 4: BUSINESS INTELLIGENCE DASHBOARD")
        print("=" * 70)
        print("\nLoading dataset...")
        
        self.df = pd.read_csv(self.data_path)
        self.df['order_date'] = pd.to_datetime(self.df['order_date'])
        
        print(f"✓ Dataset loaded: {len(self.df)} records")
        print()
        
    def calculate_kpis(self):
        """Calculate Key Performance Indicators"""
        print("Calculating KPIs...")
        
        kpis = {
            'total_revenue': self.df['total_amount'].sum(),
            'total_orders': len(self.df),
            'total_profit': self.df['profit'].sum(),
            'avg_order_value': self.df['total_amount'].mean(),
            'profit_margin': (self.df['profit'].sum() / self.df['total_amount'].sum()) * 100,
            'unique_customers': self.df['customer_id'].nunique(),
            'avg_items_per_order': self.df['quantity'].mean()
        }
        
        print("✓ KPIs calculated")
        return kpis
        
    def create_kpi_card(self, ax, title, value, prefix="", suffix="", color='#2E86AB'):
        """Create a KPI card"""
        ax.axis('off')
        
        # Background
        rect = mpatches.FancyBboxPatch((0.05, 0.1), 0.9, 0.8,
                                       boxstyle="round,pad=0.05",
                                       linewidth=2,
                                       edgecolor=color,
                                       facecolor='white',
                                       transform=ax.transAxes)
        ax.add_patch(rect)
        
        # Title
        ax.text(0.5, 0.75, title,
               ha='center', va='center',
               fontsize=11, fontweight='bold',
               color=self.colors['text'],
               transform=ax.transAxes)
        
        # Value
        if isinstance(value, (int, float)):
            if abs(value) >= 1000:
                display_value = f"{prefix}{value:,.0f}{suffix}"
            else:
                display_value = f"{prefix}{value:.2f}{suffix}"
        else:
            display_value = str(value)
            
        ax.text(0.5, 0.35, display_value,
               ha='center', va='center',
               fontsize=20, fontweight='bold',
               color=color,
               transform=ax.transAxes)
    
    def generate_dashboard(self):
        """Generate the complete BI dashboard"""
        print("\nGenerating dashboard...")
        
        # Calculate KPIs
        kpis = self.calculate_kpis()
        
        # Prepare monthly data
        self.df['year_month'] = self.df['order_date'].dt.to_period('M')
        monthly_data = self.df.groupby('year_month').agg({
            'total_amount': 'sum',
            'order_id': 'count',
            'profit': 'sum'
        }).reset_index()
        monthly_data['year_month_str'] = monthly_data['year_month'].astype(str)
        
        # Category data
        category_data = self.df.groupby('category').agg({
            'total_amount': 'sum',
            'profit': 'sum'
        }).sort_values('total_amount', ascending=False)
        
        # Regional data
        region_data = self.df.groupby('region').agg({
            'total_amount': 'sum',
            'order_id': 'count'
        }).sort_values('total_amount', ascending=False)
        
        # Top products
        top_products = self.df.groupby('product_name')['total_amount'].sum().nlargest(5).sort_values(ascending=True)
        
        # Create figure
        fig = plt.figure(figsize=(20, 12))
        fig.patch.set_facecolor('#F8F9FA')
        
        # Create grid
        gs = GridSpec(4, 4, figure=fig, hspace=0.4, wspace=0.3,
                     left=0.05, right=0.95, top=0.93, bottom=0.05)
        
        # Title
        fig.text(0.5, 0.97, 'RETAIL SALES BUSINESS INTELLIGENCE DASHBOARD',
                ha='center', va='top', fontsize=24, fontweight='bold',
                color=self.colors['text'])
        fig.text(0.5, 0.955, f'ApexPlanet Data Analytics - Task 2 | Generated: {datetime.now().strftime("%B %d, %Y")}',
                ha='center', va='top', fontsize=11, color='gray')
        
        # Row 1: KPI Cards
        ax_kpi1 = fig.add_subplot(gs[0, 0])
        self.create_kpi_card(ax_kpi1, 'TOTAL REVENUE', kpis['total_revenue'], 
                            prefix='$', color=self.colors['primary'])
        
        ax_kpi2 = fig.add_subplot(gs[0, 1])
        self.create_kpi_card(ax_kpi2, 'TOTAL ORDERS', kpis['total_orders'],
                            color=self.colors['success'])
        
        ax_kpi3 = fig.add_subplot(gs[0, 2])
        self.create_kpi_card(ax_kpi3, 'TOTAL PROFIT', kpis['total_profit'],
                            prefix='$', color=self.colors['accent'])
        
        ax_kpi4 = fig.add_subplot(gs[0, 3])
        self.create_kpi_card(ax_kpi4, 'AVG ORDER VALUE', kpis['avg_order_value'],
                            prefix='$', color=self.colors['secondary'])
        
        # Row 2: Monthly Sales Trend (spans 3 columns)
        ax_monthly = fig.add_subplot(gs[1, :3])
        ax_monthly.plot(range(len(monthly_data)), monthly_data['total_amount'],
                       marker='o', linewidth=3, markersize=8,
                       color=self.colors['primary'], label='Revenue')
        ax_monthly.fill_between(range(len(monthly_data)), monthly_data['total_amount'],
                               alpha=0.3, color=self.colors['primary'])
        ax_monthly.set_xlabel('Month', fontsize=12, fontweight='bold')
        ax_monthly.set_ylabel('Revenue ($)', fontsize=12, fontweight='bold')
        ax_monthly.set_title('Monthly Sales Trend', fontsize=14, fontweight='bold', pad=15)
        ax_monthly.set_xticks(range(len(monthly_data)))
        ax_monthly.set_xticklabels(monthly_data['year_month_str'], rotation=45, ha='right')
        ax_monthly.grid(True, alpha=0.3, linestyle='--')
        ax_monthly.legend(loc='upper left', fontsize=10)
        
        # Format y-axis
        ax_monthly.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
        
        # Row 2: Profit Margin Card
        ax_kpi5 = fig.add_subplot(gs[1, 3])
        self.create_kpi_card(ax_kpi5, 'PROFIT MARGIN', kpis['profit_margin'],
                            suffix='%', color=self.colors['success'])
        
        # Row 3: Sales by Category
        ax_category = fig.add_subplot(gs[2, :2])
        bars = ax_category.bar(range(len(category_data)), category_data['total_amount'],
                               color=[self.colors['primary'], self.colors['success'],
                                     self.colors['accent'], self.colors['secondary'],
                                     self.colors['warning']][:len(category_data)],
                               edgecolor='black', linewidth=1.5, alpha=0.8)
        ax_category.set_xlabel('Category', fontsize=12, fontweight='bold')
        ax_category.set_ylabel('Revenue ($)', fontsize=12, fontweight='bold')
        ax_category.set_title('Revenue by Category', fontsize=14, fontweight='bold', pad=15)
        ax_category.set_xticks(range(len(category_data)))
        ax_category.set_xticklabels(category_data.index, rotation=45, ha='right')
        ax_category.grid(True, alpha=0.3, axis='y', linestyle='--')
        
        # Add value labels on bars
        for i, (bar, value) in enumerate(zip(bars, category_data['total_amount'])):
            height = bar.get_height()
            ax_category.text(bar.get_x() + bar.get_width()/2., height,
                           f'${value/1000:.0f}K',
                           ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        # Format y-axis
        ax_category.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
        
        # Row 3: Sales by Region
        ax_region = fig.add_subplot(gs[2, 2:])
        colors_region = [self.colors['primary'], self.colors['success'],
                        self.colors['accent'], self.colors['secondary']][:len(region_data)]
        bars_region = ax_region.bar(range(len(region_data)), region_data['total_amount'],
                                    color=colors_region, edgecolor='black',
                                    linewidth=1.5, alpha=0.8)
        ax_region.set_xlabel('Region', fontsize=12, fontweight='bold')
        ax_region.set_ylabel('Revenue ($)', fontsize=12, fontweight='bold')
        ax_region.set_title('Revenue by Region', fontsize=14, fontweight='bold', pad=15)
        ax_region.set_xticks(range(len(region_data)))
        ax_region.set_xticklabels(region_data.index, rotation=0)
        ax_region.grid(True, alpha=0.3, axis='y', linestyle='--')
        
        # Add value labels
        for bar, value in zip(bars_region, region_data['total_amount']):
            height = bar.get_height()
            ax_region.text(bar.get_x() + bar.get_width()/2., height,
                          f'${value/1000:.0f}K',
                          ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        # Format y-axis
        ax_region.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
        
        # Row 4: Top 5 Products (spans 3 columns)
        ax_products = fig.add_subplot(gs[3, :3])
        bars_prod = ax_products.barh(range(len(top_products)), top_products.values,
                                     color=self.colors['primary'], edgecolor='black',
                                     linewidth=1.5, alpha=0.8)
        ax_products.set_yticks(range(len(top_products)))
        ax_products.set_yticklabels(top_products.index, fontsize=10)
        ax_products.set_xlabel('Revenue ($)', fontsize=12, fontweight='bold')
        ax_products.set_title('Top 5 Products by Revenue', fontsize=14, fontweight='bold', pad=15)
        ax_products.grid(True, alpha=0.3, axis='x', linestyle='--')
        
        # Add value labels
        for i, (bar, value) in enumerate(zip(bars_prod, top_products.values)):
            width = bar.get_width()
            ax_products.text(width, bar.get_y() + bar.get_height()/2.,
                           f' ${value:,.0f}',
                           va='center', fontsize=9, fontweight='bold')
        
        # Format x-axis
        ax_products.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
        
        # Row 4: Key Insights Box
        ax_insights = fig.add_subplot(gs[3, 3])
        ax_insights.axis('off')
        
        # Insights box
        rect = mpatches.FancyBboxPatch((0.05, 0.05), 0.9, 0.9,
                                       boxstyle="round,pad=0.02",
                                       linewidth=2,
                                       edgecolor=self.colors['primary'],
                                       facecolor='white',
                                       transform=ax_insights.transAxes)
        ax_insights.add_patch(rect)
        
        # Insights text
        insights_text = "KEY INSIGHTS\n\n"
        insights_text += f"• {kpis['unique_customers']} unique customers\n\n"
        insights_text += f"• {kpis['profit_margin']:.1f}% profit margin\n\n"
        insights_text += f"• {kpis['avg_items_per_order']:.1f} items/order\n\n"
        insights_text += f"• Top category:\n  {category_data.index[0]}\n\n"
        insights_text += f"• Best region:\n  {region_data.index[0]}"
        
        ax_insights.text(0.5, 0.5, insights_text,
                        ha='center', va='center',
                        fontsize=10, 
                        color=self.colors['text'],
                        transform=ax_insights.transAxes,
                        linespacing=1.5)
        
        # Save dashboard
        plt.savefig(f'{self.output_dir}/dashboard.png', dpi=300, bbox_inches='tight',
                   facecolor='#F8F9FA')
        print("✓ Dashboard saved as PNG")
        
        # Save as PDF
        try:
            from matplotlib.backends.backend_pdf import PdfPages
            with PdfPages(f'{self.output_dir}/dashboard.pdf') as pdf:
                pdf.savefig(fig, dpi=300, bbox_inches='tight', facecolor='#F8F9FA')
            print("✓ Dashboard saved as PDF")
        except Exception as e:
            print(f"⚠ Could not save PDF: {e}")
        
        plt.close()
        
        return kpis
    
    def generate_summary_report(self, kpis):
        """Generate dashboard summary report"""
        print("\nGenerating summary report...")
        
        report = []
        report.append("# BUSINESS INTELLIGENCE DASHBOARD SUMMARY\n")
        report.append(f"## Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        report.append("=" * 70 + "\n\n")
        
        report.append("## KEY PERFORMANCE INDICATORS\n\n")
        report.append(f"- **Total Revenue:** ${kpis['total_revenue']:,.2f}\n")
        report.append(f"- **Total Orders:** {kpis['total_orders']:,}\n")
        report.append(f"- **Total Profit:** ${kpis['total_profit']:,.2f}\n")
        report.append(f"- **Average Order Value:** ${kpis['avg_order_value']:,.2f}\n")
        report.append(f"- **Profit Margin:** {kpis['profit_margin']:.2f}%\n")
        report.append(f"- **Unique Customers:** {kpis['unique_customers']:,}\n")
        report.append(f"- **Average Items per Order:** {kpis['avg_items_per_order']:.2f}\n\n")
        
        report.append("## DASHBOARD COMPONENTS\n\n")
        report.append("### 1. KPI Cards\n")
        report.append("- Display critical business metrics at a glance\n")
        report.append("- Color-coded for easy interpretation\n")
        report.append("- Real-time calculations from actual data\n\n")
        
        report.append("### 2. Monthly Sales Trend\n")
        report.append("- Line chart showing revenue over time\n")
        report.append("- Identifies seasonality and growth patterns\n")
        report.append("- Helps in forecasting and planning\n\n")
        
        report.append("### 3. Revenue by Category\n")
        report.append("- Bar chart comparing category performance\n")
        report.append("- Identifies top-performing product lines\n")
        report.append("- Guides inventory and marketing decisions\n\n")
        
        report.append("### 4. Revenue by Region\n")
        report.append("- Geographic performance comparison\n")
        report.append("- Identifies growth opportunities\n")
        report.append("- Supports regional strategy development\n\n")
        
        report.append("### 5. Top 5 Products\n")
        report.append("- Highlights best-selling products\n")
        report.append("- Prioritizes stock management\n")
        report.append("- Informs promotional strategies\n\n")
        
        report.append("### 6. Key Insights Panel\n")
        report.append("- Quick reference summary\n")
        report.append("- Executive-level overview\n")
        report.append("- Action-oriented metrics\n\n")
        
        report.append("## BUSINESS RECOMMENDATIONS\n\n")
        report.append("Based on the dashboard analysis:\n\n")
        report.append("1. **Revenue Optimization**\n")
        report.append("   - Focus on high-performing categories and regions\n")
        report.append("   - Implement targeted promotions for underperforming areas\n\n")
        
        report.append("2. **Customer Retention**\n")
        report.append("   - Develop loyalty programs to increase repeat purchases\n")
        report.append("   - Personalize marketing based on customer segments\n\n")
        
        report.append("3. **Inventory Management**\n")
        report.append("   - Prioritize stock for top 5 products\n")
        report.append("   - Adjust inventory based on seasonal trends\n\n")
        
        report.append("4. **Profitability**\n")
        report.append("   - Maintain or improve current profit margin\n")
        report.append("   - Review pricing strategy for low-margin products\n\n")
        
        # Save report
        os.makedirs('reports', exist_ok=True)
        with open('reports/Dashboard_Report.md', 'w', encoding='utf-8') as f:
            f.writelines(report)
        
        print("✓ Dashboard summary report saved")

def main():
    """Main execution function"""
    print("\n" + "=" * 70)
    print(" " * 15 + "APEXPLANET DATA ANALYTICS - TASK 2")
    print(" " * 18 + "MODULE 4: BI Dashboard")
    print("=" * 70)
    print()
    
    # Initialize generator
    generator = DashboardGenerator()
    
    # Load data
    generator.load_data()
    
    # Generate dashboard
    kpis = generator.generate_dashboard()
    
    # Generate summary report
    generator.generate_summary_report(kpis)
    
    print("\n" + "=" * 70)
    print("✓ DASHBOARD GENERATION COMPLETE!")
    print("=" * 70)
    print("\nGenerated Outputs:")
    print("  📁 Dashboard PNG: dashboard/dashboard.png")
    print("  📁 Dashboard PDF: dashboard/dashboard.pdf")
    print("  📁 Summary Report: reports/Dashboard_Report.md")
    print("\n" + "=" * 70)
    print("✓ ALL MODULES COMPLETE!")
    print("=" * 70)
    print("\nProject Outputs:")
    print("  MODULE 1: Descriptive Statistics ✓")
    print("  MODULE 2: SQL Business Intelligence ✓")
    print("  MODULE 3: Correlation Analysis ✓")
    print("  MODULE 4: BI Dashboard ✓")
    print("=" * 70)
    print()

if __name__ == "__main__":
    main()
