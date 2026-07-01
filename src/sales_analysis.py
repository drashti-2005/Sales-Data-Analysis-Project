"""
Basic Sales Data Cleaning & Summary Report
==========================================
This script performs comprehensive analysis on sales data including:
- Data loading and exploration
- Data cleaning and preprocessing
- Summary statistics generation
- Business insights calculation
- Data visualization
- Report generation

Author: Data Analytics Team
Date: 2024
"""

# ============================================================================
# Step 1: Import Required Libraries
# ============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from datetime import datetime
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# Set display options for better readability
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)


# ============================================================================
# Step 2: Load and Explore Dataset
# ============================================================================

def load_dataset(file_path):
    """
    Load the sales dataset from CSV file.
    
    Parameters:
        file_path (str): Path to the CSV file
        
    Returns:
        pd.DataFrame: Loaded dataset
    """
    try:
        print("=" * 70)
        print("LOADING DATASET")
        print("=" * 70)
        
        df = pd.read_csv(file_path)
        
        print(f"\n✓ Dataset loaded successfully from: {file_path}")
        print(f"\n{'First 5 Rows:':-^70}")
        print(df.head())
        
        print(f"\n{'Dataset Shape:':-^70}")
        print(f"Rows: {df.shape[0]}")
        print(f"Columns: {df.shape[1]}")
        
        print(f"\n{'Column Names:':-^70}")
        print(list(df.columns))
        
        print(f"\n{'Data Types:':-^70}")
        print(df.dtypes)
        
        print(f"\n{'Dataset Info:':-^70}")
        print(df.info())
        
        return df
        
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        raise
    except Exception as e:
        print(f"Error loading dataset: {str(e)}")
        raise


# ============================================================================
# Step 3: Data Cleaning
# ============================================================================

def clean_dataset(df):
    """
    Perform comprehensive data cleaning operations.
    
    Parameters:
        df (pd.DataFrame): Raw dataset
        
    Returns:
        pd.DataFrame: Cleaned dataset
        dict: Cleaning statistics
    """
    print("\n" + "=" * 70)
    print("DATA CLEANING")
    print("=" * 70)
    
    # Initialize cleaning statistics
    stats = {}
    
    # Store original shape
    original_rows = df.shape[0]
    stats['original_rows'] = original_rows
    stats['original_columns'] = df.shape[1]
    
    # Check for missing values BEFORE cleaning
    print(f"\n{'Missing Values (Before Cleaning):':-^70}")
    missing_before = df.isnull().sum()
    print(missing_before)
    stats['missing_before'] = missing_before.to_dict()
    stats['total_missing_before'] = missing_before.sum()
    
    # Remove duplicate rows
    print(f"\n{'Removing Duplicates:':-^70}")
    duplicates_count = df.duplicated().sum()
    print(f"Duplicates found: {duplicates_count}")
    df = df.drop_duplicates()
    stats['duplicates_removed'] = duplicates_count
    print(f"✓ Removed {duplicates_count} duplicate rows")
    
    # Remove leading/trailing spaces from text columns
    print(f"\n{'Cleaning Text Columns:':-^70}")
    text_columns = df.select_dtypes(include=['object']).columns
    for col in text_columns:
        if col != 'Date':  # Don't strip Date column yet
            df[col] = df[col].str.strip() if df[col].dtype == 'object' else df[col]
    print(f"✓ Removed extra spaces from {len(text_columns)} text columns")
    
    # Convert Date column to datetime
    print(f"\n{'Converting Date Column:':-^70}")
    try:
        df['Date'] = pd.to_datetime(df['Date'], format='%Y-%m-%d', errors='coerce')
        print(f"✓ Date column converted to datetime format")
    except Exception as e:
        print(f"Warning: Could not convert Date column: {str(e)}")
    
    # Fill missing numerical values with median
    print(f"\n{'Filling Missing Numerical Values:':-^70}")
    numerical_columns = df.select_dtypes(include=[np.number]).columns
    for col in numerical_columns:
        missing_count = df[col].isnull().sum()
        if missing_count > 0:
            median_value = df[col].median()
            df[col].fillna(median_value, inplace=True)
            print(f"✓ Filled {missing_count} missing values in '{col}' with median: {median_value:.2f}")
    
    # Fill missing categorical values with "Unknown"
    print(f"\n{'Filling Missing Categorical Values:':-^70}")
    categorical_columns = df.select_dtypes(include=['object']).columns
    for col in categorical_columns:
        if col != 'Date':  # Skip Date column
            missing_count = df[col].isnull().sum()
            if missing_count > 0:
                df[col].fillna('Unknown', inplace=True)
                print(f"✓ Filled {missing_count} missing values in '{col}' with 'Unknown'")
    
    # Check for missing values AFTER cleaning
    print(f"\n{'Missing Values (After Cleaning):':-^70}")
    missing_after = df.isnull().sum()
    print(missing_after)
    stats['missing_after'] = missing_after.to_dict()
    stats['total_missing_after'] = missing_after.sum()
    
    stats['final_rows'] = df.shape[0]
    stats['final_columns'] = df.shape[1]
    
    print(f"\n{'Cleaning Summary:':-^70}")
    print(f"Original rows: {stats['original_rows']}")
    print(f"Final rows: {stats['final_rows']}")
    print(f"Rows removed: {stats['original_rows'] - stats['final_rows']}")
    print(f"Missing values before: {stats['total_missing_before']}")
    print(f"Missing values after: {stats['total_missing_after']}")
    
    return df, stats


def save_cleaned_dataset(df, output_path):
    """
    Save the cleaned dataset to CSV file.
    
    Parameters:
        df (pd.DataFrame): Cleaned dataset
        output_path (str): Path to save the cleaned CSV
    """
    try:
        df.to_csv(output_path, index=False)
        print(f"\n✓ Cleaned dataset saved to: {output_path}")
    except Exception as e:
        print(f"Error saving cleaned dataset: {str(e)}")
        raise


# ============================================================================
# Step 4: Summary Statistics
# ============================================================================

def generate_summary_statistics(df):
    """
    Generate comprehensive summary statistics.
    
    Parameters:
        df (pd.DataFrame): Cleaned dataset
        
    Returns:
        dict: Summary statistics
    """
    print("\n" + "=" * 70)
    print("SUMMARY STATISTICS")
    print("=" * 70)
    
    print(f"\n{'Descriptive Statistics:':-^70}")
    print(df.describe())
    
    return df.describe()


# ============================================================================
# Step 5: Business Insights
# ============================================================================

def calculate_business_insights(df):
    """
    Calculate key business insights and metrics.
    
    Parameters:
        df (pd.DataFrame): Cleaned dataset
        
    Returns:
        dict: Business insights
    """
    print("\n" + "=" * 70)
    print("BUSINESS INSIGHTS")
    print("=" * 70)
    
    insights = {}
    
    # Basic metrics
    insights['total_sales'] = df['Sales'].sum()
    insights['total_quantity'] = df['Quantity'].sum()
    insights['average_sales'] = df['Sales'].mean()
    insights['highest_sale'] = df['Sales'].max()
    insights['lowest_sale'] = df['Sales'].min()
    insights['total_products'] = df['Product'].nunique()
    insights['total_customers'] = df['Customer'].nunique()
    
    print(f"\n{'Overall Metrics:':-^70}")
    print(f"Total Sales: ${insights['total_sales']:,.2f}")
    print(f"Total Quantity Sold: {insights['total_quantity']:,.0f} units")
    print(f"Average Sales: ${insights['average_sales']:,.2f}")
    print(f"Highest Sale: ${insights['highest_sale']:,.2f}")
    print(f"Lowest Sale: ${insights['lowest_sale']:,.2f}")
    print(f"Total Unique Products: {insights['total_products']}")
    print(f"Total Unique Customers: {insights['total_customers']}")
    
    # Sales by Region
    print(f"\n{'Sales by Region:':-^70}")
    sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
    print(sales_by_region)
    insights['sales_by_region'] = sales_by_region.to_dict()
    
    # Sales by Category
    print(f"\n{'Sales by Category:':-^70}")
    sales_by_category = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    print(sales_by_category)
    insights['sales_by_category'] = sales_by_category.to_dict()
    
    # Top 10 Products by Sales
    print(f"\n{'Top 10 Products by Sales:':-^70}")
    top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(10)
    print(top_products)
    insights['top_10_products'] = top_products.to_dict()
    
    return insights


# ============================================================================
# Step 6: Data Visualization
# ============================================================================

def create_visualizations(df, output_dir):
    """
    Create and save data visualizations.
    
    Parameters:
        df (pd.DataFrame): Cleaned dataset
        output_dir (str): Directory to save visualizations
    """
    print("\n" + "=" * 70)
    print("CREATING VISUALIZATIONS")
    print("=" * 70)
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Set style for better-looking plots
    plt.style.use('seaborn-v0_8-darkgrid')
    
    # 1. Sales by Region
    print("\n1. Creating Sales by Region chart...")
    plt.figure(figsize=(10, 6))
    sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
    colors = plt.cm.Set3(range(len(sales_by_region)))
    sales_by_region.plot(kind='bar', color=colors, edgecolor='black')
    plt.title('Sales by Region', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Region', fontsize=12, fontweight='bold')
    plt.ylabel('Total Sales ($)', fontsize=12, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.grid(axis='y', alpha=0.3)
    # Add value labels on bars
    for i, v in enumerate(sales_by_region):
        plt.text(i, v + max(sales_by_region) * 0.01, f'${v:,.0f}', 
                ha='center', va='bottom', fontweight='bold')
    plt.savefig(os.path.join(output_dir, 'sales_by_region.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("   ✓ Saved: sales_by_region.png")
    
    # 2. Sales by Category
    print("\n2. Creating Sales by Category chart...")
    plt.figure(figsize=(10, 6))
    sales_by_category = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    colors = plt.cm.Pastel1(range(len(sales_by_category)))
    sales_by_category.plot(kind='bar', color=colors, edgecolor='black')
    plt.title('Sales by Category', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Category', fontsize=12, fontweight='bold')
    plt.ylabel('Total Sales ($)', fontsize=12, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.grid(axis='y', alpha=0.3)
    # Add value labels on bars
    for i, v in enumerate(sales_by_category):
        plt.text(i, v + max(sales_by_category) * 0.01, f'${v:,.0f}', 
                ha='center', va='bottom', fontweight='bold')
    plt.savefig(os.path.join(output_dir, 'sales_by_category.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("   ✓ Saved: sales_by_category.png")
    
    # 3. Top 10 Products by Sales
    print("\n3. Creating Top 10 Products chart...")
    plt.figure(figsize=(12, 7))
    top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(10)
    colors = plt.cm.tab20(range(len(top_products)))
    top_products.plot(kind='barh', color=colors, edgecolor='black')
    plt.title('Top 10 Products by Sales', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Total Sales ($)', fontsize=12, fontweight='bold')
    plt.ylabel('Product', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.grid(axis='x', alpha=0.3)
    # Add value labels on bars
    for i, v in enumerate(top_products):
        plt.text(v + max(top_products) * 0.01, i, f'${v:,.0f}', 
                va='center', fontweight='bold')
    plt.savefig(os.path.join(output_dir, 'top_products.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("   ✓ Saved: top_products.png")
    
    # 4. Monthly Sales Trend
    print("\n4. Creating Monthly Sales Trend chart...")
    if 'Date' in df.columns and pd.api.types.is_datetime64_any_dtype(df['Date']):
        plt.figure(figsize=(12, 6))
        df['Month'] = df['Date'].dt.to_period('M')
        monthly_sales = df.groupby('Month')['Sales'].sum()
        # Convert Period to string for plotting
        monthly_sales.index = monthly_sales.index.astype(str)
        plt.plot(monthly_sales.index, monthly_sales.values, marker='o', 
                linewidth=2, markersize=8, color='#2E86AB')
        plt.fill_between(range(len(monthly_sales)), monthly_sales.values, alpha=0.3, color='#2E86AB')
        plt.title('Monthly Sales Trend', fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Month', fontsize=12, fontweight='bold')
        plt.ylabel('Total Sales ($)', fontsize=12, fontweight='bold')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.grid(True, alpha=0.3)
        # Add value labels
        for i, (x, y) in enumerate(zip(monthly_sales.index, monthly_sales.values)):
            plt.text(i, y + max(monthly_sales.values) * 0.02, f'${y:,.0f}', 
                    ha='center', va='bottom', fontsize=9, fontweight='bold')
        plt.savefig(os.path.join(output_dir, 'monthly_sales.png'), dpi=300, bbox_inches='tight')
        plt.close()
        print("   ✓ Saved: monthly_sales.png")
    else:
        print("   ⚠ Skipped: Date column not available or not in datetime format")
    
    # 5. Category Distribution (Pie Chart)
    print("\n5. Creating Category Distribution pie chart...")
    plt.figure(figsize=(10, 8))
    category_counts = df['Category'].value_counts()
    colors = plt.cm.Set2(range(len(category_counts)))
    plt.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%', 
            startangle=90, colors=colors, textprops={'fontsize': 11, 'fontweight': 'bold'})
    plt.title('Product Category Distribution', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'category_distribution.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("   ✓ Saved: category_distribution.png")
    
    print(f"\n✓ All visualizations saved to: {output_dir}")


# ============================================================================
# Step 7: Generate Report
# ============================================================================

def generate_report(df, cleaning_stats, insights, output_file):
    """
    Generate a comprehensive text report.
    
    Parameters:
        df (pd.DataFrame): Cleaned dataset
        cleaning_stats (dict): Cleaning statistics
        insights (dict): Business insights
        output_file (str): Path to save the report
    """
    print("\n" + "=" * 70)
    print("GENERATING SUMMARY REPORT")
    print("=" * 70)
    
    try:
        with open(output_file, 'w') as f:
            # Header
            f.write("=" * 70 + "\n")
            f.write(" " * 15 + "SALES DATA SUMMARY REPORT\n")
            f.write("=" * 70 + "\n\n")
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 70 + "\n\n")
            
            # Dataset Shape
            f.write("DATASET SHAPE\n")
            f.write("-" * 70 + "\n")
            f.write(f"Total Rows: {cleaning_stats['final_rows']}\n")
            f.write(f"Total Columns: {cleaning_stats['final_columns']}\n\n")
            
            # Missing Values
            f.write("MISSING VALUES\n")
            f.write("-" * 70 + "\n")
            f.write("Before Cleaning:\n")
            for col, count in cleaning_stats['missing_before'].items():
                if count > 0:
                    f.write(f"  - {col}: {count}\n")
            f.write(f"Total: {cleaning_stats['total_missing_before']}\n\n")
            f.write("After Cleaning:\n")
            f.write(f"Total: {cleaning_stats['total_missing_after']}\n\n")
            
            # Duplicates Removed
            f.write("DATA QUALITY\n")
            f.write("-" * 70 + "\n")
            f.write(f"Duplicate Rows Removed: {cleaning_stats['duplicates_removed']}\n")
            f.write(f"Original Rows: {cleaning_stats['original_rows']}\n")
            f.write(f"Final Rows: {cleaning_stats['final_rows']}\n\n")
            
            # Summary Statistics
            f.write("SUMMARY STATISTICS\n")
            f.write("-" * 70 + "\n")
            f.write(f"Total Sales: ${insights['total_sales']:,.2f}\n")
            f.write(f"Total Quantity Sold: {insights['total_quantity']:,.0f} units\n")
            f.write(f"Average Sales: ${insights['average_sales']:,.2f}\n")
            f.write(f"Highest Sale: ${insights['highest_sale']:,.2f}\n")
            f.write(f"Lowest Sale: ${insights['lowest_sale']:,.2f}\n\n")
            
            # Key Insights
            f.write("KEY INSIGHTS\n")
            f.write("-" * 70 + "\n")
            f.write(f"Total Unique Products: {insights['total_products']}\n")
            f.write(f"Total Unique Customers: {insights['total_customers']}\n\n")
            
            # Top Products
            f.write("TOP 10 PRODUCTS BY SALES\n")
            f.write("-" * 70 + "\n")
            for i, (product, sales) in enumerate(insights['top_10_products'].items(), 1):
                f.write(f"{i:2}. {product:<30} ${sales:>10,.2f}\n")
            f.write("\n")
            
            # Sales by Region
            f.write("SALES BY REGION\n")
            f.write("-" * 70 + "\n")
            for region, sales in insights['sales_by_region'].items():
                percentage = (sales / insights['total_sales']) * 100
                f.write(f"{region:<15} ${sales:>12,.2f}  ({percentage:>5.1f}%)\n")
            f.write("\n")
            
            # Sales by Category
            f.write("SALES BY CATEGORY\n")
            f.write("-" * 70 + "\n")
            for category, sales in insights['sales_by_category'].items():
                percentage = (sales / insights['total_sales']) * 100
                f.write(f"{category:<15} ${sales:>12,.2f}  ({percentage:>5.1f}%)\n")
            f.write("\n")
            
            # Recommendations
            f.write("RECOMMENDATIONS\n")
            f.write("-" * 70 + "\n")
            
            # Find top region
            top_region = max(insights['sales_by_region'].items(), key=lambda x: x[1])[0]
            f.write(f"1. Focus on {top_region} region as it generates the highest sales.\n")
            
            # Find top category
            top_category = max(insights['sales_by_category'].items(), key=lambda x: x[1])[0]
            f.write(f"2. Increase inventory for {top_category} products as they are top sellers.\n")
            
            f.write("3. Implement data quality checks to reduce missing values and duplicates.\n")
            f.write("4. Consider targeted marketing campaigns in lower-performing regions.\n")
            f.write("5. Analyze customer purchase patterns for personalized recommendations.\n")
            f.write("6. Monitor monthly trends to optimize inventory management.\n")
            f.write("7. Investigate reasons for low-performing products and categories.\n")
            
            f.write("\n" + "=" * 70 + "\n")
            f.write(" " * 25 + "END OF REPORT\n")
            f.write("=" * 70 + "\n")
        
        print(f"\n✓ Summary report saved to: {output_file}")
        
    except Exception as e:
        print(f"Error generating report: {str(e)}")
        raise


# ============================================================================
# Main Function
# ============================================================================

def main():
    """
    Main function to orchestrate the entire analysis workflow.
    """
    print("\n")
    print("*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + " " * 15 + "SALES DATA ANALYSIS PROJECT" + " " * 26 + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    print("\n")
    
    # Define file paths
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    REPORTS_DIR = os.path.join(BASE_DIR, 'reports')
    
    INPUT_FILE = os.path.join(DATA_DIR, 'sales_data.csv')
    CLEANED_FILE = os.path.join(DATA_DIR, 'cleaned_sales_data.csv')
    REPORT_FILE = os.path.join(REPORTS_DIR, 'summary_report.txt')
    
    # Ensure reports directory exists
    os.makedirs(REPORTS_DIR, exist_ok=True)
    
    try:
        # Step 2: Load Dataset
        df = load_dataset(INPUT_FILE)
        
        # Step 3: Clean Dataset
        df_cleaned, cleaning_stats = clean_dataset(df)
        
        # Save Cleaned Dataset
        save_cleaned_dataset(df_cleaned, CLEANED_FILE)
        
        # Step 4: Generate Summary Statistics
        summary_stats = generate_summary_statistics(df_cleaned)
        
        # Step 5: Calculate Business Insights
        insights = calculate_business_insights(df_cleaned)
        
        # Step 6: Create Visualizations
        create_visualizations(df_cleaned, REPORTS_DIR)
        
        # Step 7: Generate Report
        generate_report(df_cleaned, cleaning_stats, insights, REPORT_FILE)
        
        # Final Summary
        print("\n" + "=" * 70)
        print("ANALYSIS COMPLETE!")
        print("=" * 70)
        print("\nAll outputs have been generated successfully:")
        print(f"  ✓ Cleaned data: {CLEANED_FILE}")
        print(f"  ✓ Visualizations: {REPORTS_DIR}")
        print(f"  ✓ Summary report: {REPORT_FILE}")
        print("\nThank you for using the Sales Data Analysis Tool!")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        print("Please check the error message and try again.\n")
        raise


# ============================================================================
# Entry Point
# ============================================================================

if __name__ == "__main__":
    main()
