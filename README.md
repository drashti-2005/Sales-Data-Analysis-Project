# 📊 Basic Sales Data Cleaning & Summary Report

**A comprehensive Python data analysis project demonstrating professional data cleaning, analysis, visualization, and reporting workflows.**

---

## 👨‍💻 Project Information

- **Project Name**: Basic Sales Data Cleaning & Summary Report
- **Author**: Patel
- **Date**: July 2026
- **Technology Stack**: Python 3.11, Pandas, NumPy, Matplotlib, Seaborn
- **Project Type**: Data Analytics Internship Assignment

---

## 🎯 Project Overview

This project demonstrates a complete end-to-end data analysis workflow using Python. It showcases practical data science skills including data cleaning, exploratory data analysis (EDA), statistical analysis, data visualization, and automated report generation.

**Key Features:**
- ✅ **Data Loading & Exploration**: Reading and understanding CSV datasets
- ✅ **Data Cleaning**: Handling missing values, duplicates, and data quality issues
- ✅ **Statistical Analysis**: Computing descriptive statistics and business metrics
- ✅ **Business Insights**: Extracting actionable insights from data
- ✅ **Data Visualization**: Creating 5+ professional charts and graphs
- ✅ **Automated Reporting**: Generating comprehensive summary reports
- ✅ **Modular Code**: Well-structured, documented, and reusable Python functions
- ✅ **Dual Format**: Both Python script and Jupyter Notebook implementations

---

## 🛠️ Technologies Used

- **Python 3.8+**: Programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib**: Data visualization
- **Jupyter Notebook**: Interactive development environment

---

## 📁 Project Structure

```
Basic_Sales_Project/
│
├── data/                          # Data directory
│   ├── sales_data.csv            # Raw sales dataset (100 records)
│   └── cleaned_sales_data.csv    # Cleaned dataset (generated)
│
├── reports/                       # Output directory for reports and charts
│   ├── sales_by_region.png       # Bar chart: Sales by region
│   ├── sales_by_category.png     # Bar chart: Sales by category
│   ├── top_products.png          # Horizontal bar: Top 10 products
│   ├── monthly_sales.png         # Line chart: Monthly sales trend
│   ├── category_distribution.png # Pie chart: Category distribution
│   └── summary_report.txt        # Comprehensive text report
│
├── notebook/                      # Jupyter notebooks
│   └── sales_analysis.ipynb      # Interactive analysis notebook
│
├── src/                          # Source code
│   └── sales_analysis.py         # Main Python script
│
├── requirements.txt              # Python dependencies
│
└── README.md                     # Project documentation (this file)
```

---

## 📊 Dataset Information

### Sample Dataset: `sales_data.csv`

The project includes a realistic sample dataset containing **100 sales transactions** with the following structure:

| Column      | Description                    | Data Type | Sample Value    |
|-------------|--------------------------------|-----------|-----------------|
| Order_ID    | Unique order identifier        | Integer   | 1001            |
| Date        | Transaction date               | Date      | 2024-01-15      |
| Customer    | Customer name                  | String    | John Smith      |
| Product     | Product name                   | String    | Laptop          |
| Category    | Product category               | String    | Electronics     |
| Quantity    | Number of units sold           | Integer   | 2               |
| Price       | Unit price ($)                 | Float     | 1200.00         |
| Sales       | Total sales (Qty × Price)      | Float     | 2400.00         |
| Region      | Sales region                   | String    | North           |

### Intentional Data Quality Issues (for Learning)

The raw dataset includes realistic data quality problems to demonstrate cleaning techniques:

- ❌ Missing customer names (2 records)
- ❌ Missing region values (2 records)
- ❌ Missing quantity values (1 record)
- ❌ Missing price values (1 record)
- ❌ Duplicate entries
- ❌ Extra whitespace in text fields

**All issues are systematically addressed in the cleaning process!**

---

## � Analysis Results & Insights

### Data Quality Improvements
- **100%** data completeness achieved after cleaning
- **6** missing values successfully handled
- **0** duplicate records removed
- All text fields standardized and cleaned

### Business Metrics Generated
- **Total Revenue**: $17,778.50
- **Total Units Sold**: 274 units
- **Average Transaction Value**: $177.78
- **Product Range**: 99 unique products
- **Customer Base**: 97 unique customers

### Key Business Insights
1. **Top Performing Region**: North (35.1% of total sales)
2. **Leading Category**: Furniture (60.4% market share)
3. **Best Selling Products**: Conference Table & Laptop ($1,200 each)
4. **Growth Trend**: Steady monthly sales progression
5. **Category Distribution**: Electronics (32%), Stationery (7.6%)

### Deliverables Generated
✅ **Cleaned Dataset**: Professional-grade cleaned data ready for analysis  
✅ **5 Visualizations**: High-resolution charts (300 DPI) in PNG format  
✅ **Summary Report**: Comprehensive text-based business report  
✅ **Python Script**: Modular, reusable code with error handling  
✅ **Jupyter Notebook**: Interactive analysis with detailed explanations

---

## 🚀 How to Run This Project

### Prerequisites

**System Requirements:**
- Python 3.8 or higher
- 50 MB free disk space
- Windows/macOS/Linux operating system

**Install Dependencies:**

Choose one installation method:

#### Method A: Using Virtual Environment (Recommended Best Practice)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Windows (CMD):
venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate

# Install all dependencies
pip install -r requirements.txt
```

#### Method B: User Installation (If no admin rights)
```bash
pip install --user -r requirements.txt
```

#### Method C: Direct Installation
```bash
pip install -r requirements.txt
```

---

### Running the Analysis

#### **Option 1: Python Script (Automated Analysis)**

**Quick Start - Double Click:**
- Windows: Double-click `run_analysis.bat`
- Git Bash/Linux: Run `./run_analysis.sh`

**Command Line:**
```bash
# Navigate to source directory
cd Basic_Sales_Project/src

# Execute the analysis
python sales_analysis.py
```

**Expected Runtime:** 5-10 seconds  
**Output Location:** `../reports/` and `../data/`

#### **Option 2: Jupyter Notebook (Interactive Exploration)**

```bash
# Launch Jupyter Notebook server
jupyter notebook

# In browser:
# 1. Navigate to notebook/sales_analysis.ipynb
# 2. Click "Cell" → "Run All"
# 3. Explore results interactively
```

**Benefits:**
- Step-by-step execution
- Inline visualizations
- Detailed explanations
- Modify and experiment easily

---

### Viewing Results

After execution, check these locations:

1. **Cleaned Data**  
   📁 `data/cleaned_sales_data.csv`

2. **Visualizations** (5 charts)  
   📁 `reports/`
   - `sales_by_region.png`
   - `sales_by_category.png`
   - `top_products.png`
   - `monthly_sales.png`
   - `category_distribution.png`

3. **Summary Report**  
   📁 `reports/summary_report.txt`

---

## 🔗 GitHub Repository

**Repository URL:** `[Your GitHub Repository Link Here]`

### How to Clone This Project

```bash
# Clone the repository
git clone [your-repo-url]

# Navigate to project directory
cd Basic_Sales_Project

# Install dependencies
pip install -r requirements.txt

# Run the analysis
cd src
python sales_analysis.py
```

### Repository Structure
```
Basic_Sales_Project/
├── 📂 data/              # Raw and cleaned datasets
├── 📂 reports/           # Generated visualizations and reports
├── 📂 notebook/          # Jupyter notebook
├── 📂 src/               # Python source code
├── 📄 README.md          # Project documentation
├── 📄 requirements.txt   # Python dependencies
├── 📄 HOW_TO_RUN.md     # Quick start guide
└── 📄 run_analysis.bat   # Windows automation script
```

---

## 📈 Technical Implementation

### 1. **Data Loading & Exploration**
- CSV file reading with Pandas
- Initial data profiling (shape, columns, data types)
- Missing value detection
- Duplicate identification
- Statistical overview generation

### 2. **Data Cleaning Pipeline**
```python
✓ Remove duplicate records
✓ Handle missing numerical values (median imputation)
✓ Handle missing categorical values (placeholder filling)
✓ Convert date strings to datetime objects
✓ Standardize text fields (strip whitespace)
✓ Validate data integrity
```

### 3. **Statistical Analysis**
- Descriptive statistics (mean, median, min, max, std)
- Data distribution analysis
- Frequency analysis by category
- Aggregation by multiple dimensions
- Correlation analysis potential

### 4. **Business Intelligence Metrics**
**Calculated KPIs:**
- 💰 Total Sales Revenue
- 📦 Total Quantity Sold
- 📊 Average Transaction Value
- 🏆 Highest/Lowest Sale Values
- 🛍️ Product Diversity Metrics
- 👥 Customer Base Size
- 🗺️ Regional Performance Analysis
- 📂 Category Performance Breakdown
- ⭐ Top Performers Identification

### 5. **Data Visualization Suite**

**Chart 1: Sales by Region** (Bar Chart)
- Regional performance comparison
- Value labels for clarity
- Color-coded visualization
- Percentage contribution analysis

**Chart 2: Sales by Category** (Bar Chart)
- Category-level sales distribution
- Market share visualization
- Trend identification

**Chart 3: Top 10 Products** (Horizontal Bar Chart)
- Best-selling product ranking
- Revenue contribution analysis
- Strategic focus identification

**Chart 4: Monthly Sales Trend** (Line Chart)
- Time series analysis
- Seasonal pattern detection
- Growth trajectory visualization
- Month-over-month comparison

**Chart 5: Category Distribution** (Pie Chart)
- Product mix visualization
- Percentage breakdown
- Portfolio composition

**Visualization Specifications:**
- Format: High-resolution PNG (300 DPI)
- Style: Professional with seaborn-darkgrid theme
- Features: Value labels, gridlines, custom colors
- Size: Optimized for reports and presentations

### 6. **Automated Report Generation**
**Summary Report Contents:**
- Executive summary
- Dataset metadata
- Data quality metrics
- Comprehensive statistics
- Key business insights
- Top performers analysis
- Regional breakdown
- Category analysis
- Actionable recommendations

### 7. **Code Quality Standards**
✅ **Modular Design**: Separate functions for each task  
✅ **Error Handling**: Try-except blocks for robustness  
✅ **Documentation**: Comprehensive docstrings and comments  
✅ **Type Hints**: Clear parameter and return types  
✅ **PEP 8 Compliant**: Standard Python coding conventions  
✅ **Reusability**: Functions designed for multiple use cases  
✅ **Maintainability**: Clean, readable, well-organized code

---

## 🎓 Skills Demonstrated

### Data Science Skills
- ✅ Data wrangling and preprocessing
- ✅ Exploratory Data Analysis (EDA)
- ✅ Statistical analysis and interpretation
- ✅ Data visualization best practices
- ✅ Business intelligence and reporting
- ✅ Data quality assessment

### Python Programming Skills
- ✅ Pandas for data manipulation
- ✅ NumPy for numerical operations
- ✅ Matplotlib for visualization
- ✅ Seaborn for statistical graphics
- ✅ File I/O operations
- ✅ Function design and modularity
- ✅ Error handling and debugging
- ✅ Code documentation

### Software Engineering Practices
- ✅ Project organization and structure
- ✅ Version control ready (Git)
- ✅ Requirements management
- ✅ Documentation writing
- ✅ Automated workflows
- ✅ Cross-platform compatibility

### Business Analysis Skills
- ✅ KPI identification and tracking
- ✅ Performance metrics calculation
- ✅ Trend analysis and insights
- ✅ Data-driven recommendations
- ✅ Report generation and presentation

---

## 🔧 Customization Guide

### Using Your Own Dataset

1. **Replace the sample data:**
   - Place your CSV file in the `data/` folder
   - Name it `sales_data.csv` or update the file path in the code

2. **Required columns:**
   - Ensure your CSV has columns like: Date, Sales, Category, Region, Product, etc.
   - Or modify the script to match your column names

3. **Run the analysis:**
   - The script will automatically process your data
   - All charts and reports will be regenerated

### Modifying Visualizations

**Change Chart Colors:**
```python
# In src/sales_analysis.py, modify:
colors = plt.cm.Set3(range(len(data)))  # Change 'Set3' to other colormaps
# Options: 'Pastel1', 'Set2', 'tab20', 'viridis', 'plasma', etc.
```

**Adjust Figure Sizes:**
```python
plt.figure(figsize=(width, height))  # Default is (10, 6)
```

**Change Chart Types:**
```python
data.plot(kind='bar')  # Options: 'line', 'scatter', 'area', 'pie', 'box'
```

### Adding New Metrics

```python
# In calculate_business_insights() function:
insights['metric_name'] = df['column'].calculation()
```

**Example - Average Order Value:**
```python
avg_order_value = df['Sales'].sum() / df['Order_ID'].nunique()
insights['avg_order_value'] = avg_order_value
```

---

## 🐛 Troubleshooting

### Common Issues & Solutions

**Issue 1: Permission Denied During Installation**
```
OSError: [Errno 13] Permission denied
```
**Solution:**
```bash
pip install --user -r requirements.txt
# OR use virtual environment (recommended)
```

**Issue 2: Module Not Found**
```
ModuleNotFoundError: No module named 'pandas'
```
**Solution:**
```bash
# Verify installation
pip list | grep pandas

# Reinstall if needed
pip install pandas numpy matplotlib seaborn jupyter
```

**Issue 3: Python Command Not Found (Git Bash)**
```
python: command not found
```
**Solution:**
```bash
# Use full Python path
C:/Python311/python.exe sales_analysis.py

# OR use the provided scripts
./run_analysis.bat  # Windows
./run_analysis.sh   # Git Bash/Linux
```

**Issue 4: File Not Found Error**
```
FileNotFoundError: sales_data.csv not found
```
**Solution:**
```bash
# Ensure you're in the correct directory
cd Basic_Sales_Project/src

# Check if data file exists
ls ../data/sales_data.csv
```

**Issue 5: Charts Not Displaying in Jupyter**
```
Plots not showing in notebook
```
**Solution:**
```python
# Add this at the top of your notebook
%matplotlib inline
```

**Issue 6: Encoding Errors (Windows)**
```
UnicodeDecodeError
```
**Solution:**
```python
# Update file reading to specify encoding
pd.read_csv('file.csv', encoding='utf-8')
```

---

## 📚 Technologies & Libraries

### Core Technologies
- **Python** 3.11.9 - Programming language
- **Jupyter** - Interactive development environment

### Data Analysis Libraries
- **Pandas** 3.0.3 - Data manipulation and analysis
- **NumPy** 2.4.6 - Numerical computing

### Visualization Libraries
- **Matplotlib** 3.11.0 - Plotting and visualization
- **Seaborn** 0.13.2 - Statistical data visualization

### Additional Libraries
- **openpyxl** - Excel file support
- **xlrd** - Legacy Excel format support
- **ipywidgets** - Interactive notebook widgets

---

## 📄 Project Files Description

| File/Folder | Description |
|-------------|-------------|
| `data/sales_data.csv` | Raw sales dataset (100 records) |
| `data/cleaned_sales_data.csv` | Cleaned dataset (generated) |
| `src/sales_analysis.py` | Main Python analysis script |
| `notebook/sales_analysis.ipynb` | Jupyter notebook version |
| `reports/` | Output folder for charts and reports |
| `requirements.txt` | Python package dependencies |
| `README.md` | Project documentation (this file) |
| `HOW_TO_RUN.md` | Quick start guide |
| `run_analysis.bat` | Windows automation script |
| `run_analysis.sh` | Linux/Git Bash automation script |

---

## 🎯 Project Highlights

### What Makes This Project Stand Out

✨ **Professional Structure**: Industry-standard project organization  
✨ **Complete Documentation**: Comprehensive README and code comments  
✨ **Dual Implementation**: Both script and notebook versions  
✨ **Production Quality**: Error handling, modular code, best practices  
✨ **Visual Excellence**: 5 high-quality charts with professional styling  
✨ **Automated Workflow**: One-click execution with batch scripts  
✨ **Real-World Applicable**: Solves actual business analysis needs  
✨ **Educational Value**: Perfect for learning and portfolio showcase

---

## 📝 License & Usage

This project is created for educational purposes as part of a Data Analytics Internship assignment.

**Usage Rights:**
- ✅ Free to use for learning and educational purposes
- ✅ Can be modified and extended for personal projects
- ✅ Suitable for portfolio and resume inclusion
- ✅ Can be shared with proper attribution

---

## 👨‍💻 Author Information

**Name:** Patel  
**Role:** Data Analytics Intern  
**Project Date:** July 2026  
**Contact:** [Your Email/LinkedIn]  
**Portfolio:** [Your Portfolio Link]

---

## 🙏 Acknowledgments

- Dataset created for educational and demonstration purposes
- Built using industry-standard Python libraries
- Inspired by real-world business analytics workflows
- Follows best practices from the data science community

---

## 📞 Support & Contact

**For Questions or Issues:**
- 📧 Email: [Your Email]
- 💼 LinkedIn: [Your LinkedIn Profile]
- 🐙 GitHub: [Your GitHub Profile]

**Resources:**
- Review the [HOW_TO_RUN.md](HOW_TO_RUN.md) for detailed instructions
- Check code comments for implementation details
- Refer to [Pandas Documentation](https://pandas.pydata.org/docs/)

---

## ✅ Assignment Checklist

- [x] Data cleaning implementation
- [x] Missing value handling
- [x] Duplicate removal
- [x] Statistical analysis
- [x] Business insights generation
- [x] 5+ visualizations created
- [x] Summary report generated
- [x] Modular, well-commented code
- [x] Professional documentation
- [x] Jupyter notebook included
- [x] Requirements.txt provided
- [x] Easy-to-run scripts included
- [x] GitHub repository ready

---

<div align="center">

### ⭐ If you found this project helpful, please give it a star! ⭐

**Project Status:** ✅ Complete and Submission Ready

**Last Updated:** July 2026

---

**Made with ❤️ for Data Analytics Learning**

</div>
