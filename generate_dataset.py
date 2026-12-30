"""
Generate Retail Sales Dataset for ApexPlanet Task 2
This script creates a realistic retail sales dataset for analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
NUM_RECORDS = 1000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

# Business data
REGIONS = ['North', 'South', 'East', 'West']
CATEGORIES = {
    'Electronics': ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Smart Watch', 'Camera'],
    'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Dress', 'Hoodie'],
    'Home & Kitchen': ['Blender', 'Coffee Maker', 'Toaster', 'Vacuum Cleaner', 'Air Fryer', 'Mixer'],
    'Books': ['Fiction Novel', 'Business Book', 'Cookbook', 'Biography', 'Self-Help Book', 'Technical Manual'],
    'Sports': ['Yoga Mat', 'Dumbbells', 'Tennis Racket', 'Football', 'Running Shoes', 'Bicycle']
}

# Price ranges by category (min, max)
PRICE_RANGES = {
    'Electronics': (50, 1500),
    'Clothing': (15, 150),
    'Home & Kitchen': (25, 400),
    'Books': (10, 50),
    'Sports': (20, 800)
}

# Generate customer names
FIRST_NAMES = ['John', 'Emma', 'Michael', 'Sophia', 'William', 'Olivia', 'James', 'Ava', 
               'Robert', 'Isabella', 'David', 'Mia', 'Richard', 'Charlotte', 'Joseph', 
               'Amelia', 'Thomas', 'Harper', 'Daniel', 'Evelyn']
LAST_NAMES = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 
              'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 
              'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin']

def generate_dataset():
    """Generate the complete retail sales dataset"""
    
    data = []
    
    for i in range(1, NUM_RECORDS + 1):
        # Generate order date
        days_between = (END_DATE - START_DATE).days
        random_days = random.randint(0, days_between)
        order_date = START_DATE + timedelta(days=random_days)
        
        # Generate customer info
        customer_id = f"CUST{random.randint(1000, 9999)}"
        customer_name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        
        # Generate region
        region = random.choice(REGIONS)
        
        # Generate product info
        category = random.choice(list(CATEGORIES.keys()))
        product_name = random.choice(CATEGORIES[category])
        
        # Generate quantity (weighted towards lower quantities)
        quantity = np.random.choice([1, 2, 3, 4, 5, 6, 7, 8], 
                                   p=[0.4, 0.25, 0.15, 0.1, 0.05, 0.03, 0.01, 0.01])
        
        # Generate unit price based on category
        min_price, max_price = PRICE_RANGES[category]
        unit_price = round(random.uniform(min_price, max_price), 2)
        
        # Calculate total amount
        total_amount = round(quantity * unit_price, 2)
        
        # Calculate profit (20-35% margin with some variation)
        profit_margin = random.uniform(0.15, 0.35)
        profit = round(total_amount * profit_margin, 2)
        
        # Create record
        record = {
            'order_id': f"ORD{i:05d}",
            'order_date': order_date.strftime('%Y-%m-%d'),
            'customer_id': customer_id,
            'customer_name': customer_name,
            'region': region,
            'category': category,
            'product_name': product_name,
            'quantity': quantity,
            'unit_price': unit_price,
            'total_amount': total_amount,
            'profit': profit
        }
        
        data.append(record)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Sort by order date
    df = df.sort_values('order_date').reset_index(drop=True)
    
    return df

def main():
    """Main execution function"""
    print("Generating Retail Sales Dataset...")
    print(f"Records to generate: {NUM_RECORDS}")
    print(f"Date range: {START_DATE.date()} to {END_DATE.date()}")
    print("-" * 50)
    
    # Generate dataset
    df = generate_dataset()
    
    # Create directories
    import os
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    
    # Save dataset
    raw_path = 'data/raw/retail_sales_data.csv'
    processed_path = 'data/processed/retail_sales_cleaned.csv'
    
    df.to_csv(raw_path, index=False)
    df.to_csv(processed_path, index=False)
    
    print(f"✓ Dataset saved to: {raw_path}")
    print(f"✓ Dataset saved to: {processed_path}")
    print("-" * 50)
    
    # Display summary
    print("\nDataset Summary:")
    print(f"Total Records: {len(df)}")
    print(f"Date Range: {df['order_date'].min()} to {df['order_date'].max()}")
    print(f"Total Revenue: ${df['total_amount'].sum():,.2f}")
    print(f"Total Profit: ${df['profit'].sum():,.2f}")
    print(f"\nCategories: {', '.join(df['category'].unique())}")
    print(f"Regions: {', '.join(df['region'].unique())}")
    print(f"Unique Customers: {df['customer_id'].nunique()}")
    
    print("\n✓ Dataset generation complete!")

if __name__ == "__main__":
    main()
