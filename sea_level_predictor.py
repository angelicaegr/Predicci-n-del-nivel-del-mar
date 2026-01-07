import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Import the data
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Create scatter plot
    plt.figure(figsize=(12, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', s=10, label='Original Data')

    # 3. Create first line of best fit (using all data)
    # Calculate linear regression
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Create x-axis for prediction (1880 to 2050)
    x_pred_all = pd.Series([i for i in range(1880, 2051)])
    # Calculate y-axis using the formula y = mx + c
    y_pred_all = res_all.slope * x_pred_all + res_all.intercept
    
    plt.plot(x_pred_all, y_pred_all, 'r', label='Best Fit: 1880-2050')

    # 4. Create second line of best fit (using data from 2000 onwards)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    # Create x-axis for prediction (2000 to 2050)
    x_pred_recent = pd.Series([i for i in range(2000, 2051)])
    y_pred_recent = res_recent.slope * x_pred_recent + res_recent.intercept
    
    plt.plot(x_pred_recent, y_pred_recent, 'green', label='Best Fit: 2000-2050')

    # 5. Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save plot and return data for testing (as per boilerplate requirements)
    plt.savefig('sea_level_plot.png')
    
    return plt.gca()
    
