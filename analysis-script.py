import pandas as pd
def calculate_yoy_growth(file_path="C:\\Users\\Nithin\\OneDrive\\Documents\\ElevateLabs+Data\\Task4\\Books_Data_Clean.csv"):
    """
    Loads book data, cleans the Publishing Year, calculates annual Gross Sales,
    and determines the Year-over-Year (YoY) growth percentage.
    """
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return
    df.dropna(subset=['Publishing Year'], inplace=True)
    df['Publishing Year'] = df['Publishing Year'].astype(int)
    annual_sales = df.groupby('Publishing Year')['gross sales'].sum().reset_index()
    annual_sales.rename(columns={'gross sales': 'Annual Gross Sales'}, inplace=True)
    annual_sales['Previous Year Sales'] = annual_sales['Annual Gross Sales'].shift(1)
    annual_sales['YoY Change ($)'] = annual_sales['Annual Gross Sales'] - annual_sales['Previous Year Sales']
    annual_sales['YoY Growth (%)'] = (
        annual_sales['YoY Change ($)'] / annual_sales['Previous Year Sales']
    ) * 100
    print("--- Annual Sales and YoY Growth Analysis ---")
    print(annual_sales.tail(10).to_markdown(index=False, numalign="left", stralign="left"))
    annual_sales.to_csv('Annual_Sales_YoY_Analysis.csv', index=False)
    print("\nSaved analysis results to Annual_Sales_YoY_Analysis.csv")
if __name__ == "__main__":
    calculate_yoy_growth()