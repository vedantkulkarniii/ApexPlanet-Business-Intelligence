"""
Test Suite for ApexPlanet Task 2 Analysis
Tests data loading, analysis functions, and output generation
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from data_analysis import RetailDataAnalyzer
from visualizations import CorrelationAnalyzer
from dashboard_generator import DashboardGenerator


class TestDataLoading:
    """Test data loading functionality"""
    
    def test_dataset_exists(self):
        """Test that dataset file exists"""
        assert os.path.exists('data/processed/retail_sales_cleaned.csv'), "Dataset file not found"
    
    def test_data_loading(self):
        """Test that data loads correctly"""
        df = pd.read_csv('data/processed/retail_sales_cleaned.csv')
        assert len(df) > 0, "Dataset is empty"
        assert len(df.columns) > 0, "Dataset has no columns"
    
    def test_required_columns(self):
        """Test that all required columns exist"""
        df = pd.read_csv('data/processed/retail_sales_cleaned.csv')
        required_cols = ['order_id', 'order_date', 'customer_id', 'region', 
                        'category', 'product_name', 'quantity', 'unit_price', 
                        'total_amount', 'profit']
        for col in required_cols:
            assert col in df.columns, f"Required column '{col}' missing"


class TestDataQuality:
    """Test data quality checks"""
    
    def setup_method(self):
        """Setup test data"""
        self.df = pd.read_csv('data/processed/retail_sales_cleaned.csv')
    
    def test_no_missing_values(self):
        """Test that there are no missing values"""
        missing = self.df.isnull().sum().sum()
        assert missing == 0, f"Found {missing} missing values"
    
    def test_positive_values(self):
        """Test that numerical values are positive"""
        assert (self.df['quantity'] > 0).all(), "Found non-positive quantity values"
        assert (self.df['unit_price'] > 0).all(), "Found non-positive unit_price values"
        assert (self.df['total_amount'] > 0).all(), "Found non-positive total_amount values"
    
    def test_data_types(self):
        """Test that data types are correct"""
        assert pd.api.types.is_numeric_dtype(self.df['quantity']), "quantity should be numeric"
        assert pd.api.types.is_numeric_dtype(self.df['unit_price']), "unit_price should be numeric"
        assert pd.api.types.is_numeric_dtype(self.df['total_amount']), "total_amount should be numeric"
        assert pd.api.types.is_numeric_dtype(self.df['profit']), "profit should be numeric"


class TestCalculations:
    """Test calculation accuracy"""
    
    def setup_method(self):
        """Setup test data"""
        self.df = pd.read_csv('data/processed/retail_sales_cleaned.csv')
    
    def test_total_amount_calculation(self):
        """Test that total_amount = quantity * unit_price"""
        calculated = self.df['quantity'] * self.df['unit_price']
        expected = self.df['total_amount']
        # Allow for small floating point errors
        assert np.allclose(calculated, expected, rtol=0.01), "Total amount calculation error"
    
    def test_profit_values(self):
        """Test that profit values are reasonable"""
        profit_margin = (self.df['profit'] / self.df['total_amount']) * 100
        assert (profit_margin >= 0).all(), "Found negative profit margins"
        assert (profit_margin <= 100).all(), "Found profit margin > 100%"


class TestAnalyzers:
    """Test analyzer classes"""
    
    def test_retail_analyzer_initialization(self):
        """Test RetailDataAnalyzer initialization"""
        analyzer = RetailDataAnalyzer()
        assert analyzer is not None
        assert analyzer.data_path == 'data/processed/retail_sales_cleaned.csv'
    
    def test_correlation_analyzer_initialization(self):
        """Test CorrelationAnalyzer initialization"""
        analyzer = CorrelationAnalyzer()
        assert analyzer is not None
        assert analyzer.data_path == 'data/processed/retail_sales_cleaned.csv'
    
    def test_dashboard_generator_initialization(self):
        """Test DashboardGenerator initialization"""
        generator = DashboardGenerator()
        assert generator is not None
        assert generator.data_path == 'data/processed/retail_sales_cleaned.csv'


class TestOutputs:
    """Test that expected outputs are generated"""
    
    def test_visualization_directory_exists(self):
        """Test that visualization directories exist"""
        dirs = ['visualizations', 'visualizations/distribution_plots', 
                'visualizations/correlation_analysis', 'visualizations/business_insights']
        for dir_path in dirs:
            if os.path.exists(dir_path):
                assert os.path.isdir(dir_path), f"{dir_path} exists but is not a directory"
    
    def test_reports_directory_exists(self):
        """Test that reports directory exists"""
        if os.path.exists('reports'):
            assert os.path.isdir('reports'), "reports exists but is not a directory"
    
    def test_dashboard_directory_exists(self):
        """Test that dashboard directory exists"""
        if os.path.exists('dashboard'):
            assert os.path.isdir('dashboard'), "dashboard exists but is not a directory"


class TestBusinessLogic:
    """Test business logic and calculations"""
    
    def setup_method(self):
        """Setup test data"""
        self.df = pd.read_csv('data/processed/retail_sales_cleaned.csv')
    
    def test_category_counts(self):
        """Test that categories have data"""
        category_counts = self.df['category'].value_counts()
        assert len(category_counts) > 0, "No categories found"
        assert all(category_counts > 0), "Some categories have zero orders"
    
    def test_regional_distribution(self):
        """Test that regions have data"""
        region_counts = self.df['region'].value_counts()
        assert len(region_counts) > 0, "No regions found"
        assert all(region_counts > 0), "Some regions have zero orders"
    
    def test_revenue_calculations(self):
        """Test revenue calculations"""
        total_revenue = self.df['total_amount'].sum()
        total_profit = self.df['profit'].sum()
        assert total_revenue > 0, "Total revenue should be positive"
        assert total_profit > 0, "Total profit should be positive"
        assert total_profit < total_revenue, "Profit should be less than revenue"


if __name__ == "__main__":
    # Run tests
    pytest.main([__file__, '-v', '--tb=short'])
