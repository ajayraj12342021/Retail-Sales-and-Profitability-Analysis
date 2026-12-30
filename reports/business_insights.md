# Business Insights – Retail Sales and Profitability Analysis

## 1. Introduction

This project analyses retail sales and profitability data to understand business performance, identify profitable product categories, compare regional performance, evaluate customer segments and discover opportunities for improving profitability.

The analysis uses Python, Pandas, NumPy, Microsoft Excel and Power BI.

The primary objective is to transform raw retail data into meaningful business insights and actionable recommendations that can support better business decisions.

## 2. Dataset Overview

The analysis is based on the Sample Superstore dataset.

| Dataset Information | Value |
|---|---:|
| Total Records | 10,194 |
| Total Columns | 21 |
| Total Orders | 5,111 |
| Total Customers | 804 |
| Unique Products | 1,862 |
| Earliest Order Date | 3 January 2023 |
| Latest Order Date | 30 December 2026 |
| Missing Values in Cleaned Data | 0 |
| Duplicate Rows in Cleaned Data | 0 |

### Data Quality Observations

- The cleaned dataset contains 10,194 records and 21 columns.
- Duplicate rows were removed during the data-cleaning process. No duplicate rows remain in the cleaned dataset.
- No missing values remain in the cleaned dataset.
- The Order Date and Ship Date columns were converted into appropriate date formats.
- Text columns were cleaned to maintain consistency.
- Sales, Quantity, Discount and Profit columns were retained in appropriate numerical formats.

## 3. Overall Business Performance

The business generated approximately $2.33 million in sales and $292,296.81 in total profit.

### Key Performance Indicators

| KPI | Value |
|---|---:|
| Total Sales | $2,326,534.35 |
| Total Profit | $292,296.81 |
| Total Quantity Sold | 38,654 |
| Total Orders | 5,111 |
| Total Customers | 804 |
| Unique Products | 1,862 |
| Profit Margin | 12.56% |
| Average Order Value | $455.20 |
| Average Discount | 15.54% |

### Business Insights

- The business generated more than $2.32 million in total sales.
- The overall profit margin was 12.56%, meaning approximately $12.56 in profit was generated for every $100 in sales.
- The business processed 5,111 unique orders from 804 customers.
- The average order value was approximately $455.20.
- The results indicate that the business was profitable overall, although profitability varied across product categories, regions and customer segments.

### Recommendations

- Maintain overall sales performance while focusing on improving profit margins.
- Identify categories and products that generate low or negative profits.
- Monitor sales, profit and discount performance regularly.
- Use profitability metrics alongside revenue when evaluating business performance.

## 4. Sales and Profit by Category

The dataset contains three main product categories.

| Category | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Furniture | $754,747.76 | $19,730.00 | 2.61% |
| Office Supplies | $731,893.31 | $126,023.44 | 17.22% |
| Technology | $839,893.28 | $146,543.38 | 17.45% |

### Business Insights

- Technology generated the highest sales and profit among all three categories.
- Office Supplies generated slightly lower sales than Furniture but significantly higher profit.
- Furniture had the lowest profit margin at 2.61%.
- Despite generating substantial sales, Furniture contributed comparatively little profit.
- Technology and Office Supplies demonstrated considerably stronger profitability.

### Recommendations

- Continue supporting Technology products because of their strong sales and profit contribution.
- Maintain the performance of Office Supplies by focusing on products with healthy profit margins.
- Investigate Furniture pricing, product costs and discount practices.
- Identify Furniture products that generate low or negative profits and evaluate opportunities to improve their profitability.

## 5. Regional Sales and Profit Analysis

The business operates across four regions.

| Region | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| West | $739,813.61 | $110,798.82 | 14.98% |
| East | $691,828.17 | $94,883.26 | 13.71% |
| Central | $503,170.67 | $39,865.31 | 7.92% |
| South | $391,721.90 | $46,749.43 | 11.93% |

### Business Insights

- West recorded the highest sales and profit among all four regions.
- East also demonstrated strong profitability with a margin of 13.71%.
- Central generated more sales than South but earned less profit.
- Central had the lowest regional profit margin at 7.92%.
- South generated lower sales than Central but achieved a higher profit margin.

### Recommendations

- Maintain strong business performance in the West and East regions.
- Investigate the reasons behind Central's lower profit margin.
- Review product mix, discount levels and operating costs in Central.
- Evaluate the factors contributing to South's better profit margin despite its lower sales.

## 6. Customer Segment Analysis

The sales and profit performance of the three customer segments is shown below.

| Segment | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Consumer | $1,170,659.79 | $136,371.45 | 11.65% |
| Corporate | $715,806.13 | $94,249.64 | 13.17% |
| Home Office | $440,068.43 | $61,675.73 | 14.02% |

### Business Insights

- Consumer contributed the highest sales and total profit.
- Corporate generated a higher profit margin than Consumer.
- Home Office generated the lowest sales but achieved the highest profit margin at 14.02%.
- Consumer is the largest contributor to revenue, while Home Office demonstrates stronger profitability relative to its sales.

### Recommendations

- Focus on retaining Consumer customers because they contribute the largest share of sales.
- Explore opportunities to increase Corporate sales while maintaining profitability.
- Identify opportunities to expand Home Office sales without reducing its comparatively higher profit margin.
- Develop customer-segment-specific marketing strategies based on purchasing behaviour.

## 7. Monthly Sales Analysis

Monthly sales were calculated by combining sales from the same calendar month across all four years.

| Month | Total Sales |
|---|---:|
| January | $96,069.52 |
| February | $59,751.25 |
| March | $210,672.09 |
| April | $138,098.75 |
| May | $158,765.03 |
| June | $153,460.00 |
| July | $149,001.71 |
| August | $161,821.92 |
| September | $308,883.67 |
| October | $207,126.26 |
| November | $352,665.99 |
| December | $330,218.18 |

### Business Insights

- November recorded the highest combined monthly sales.
- December recorded the second-highest combined sales.
- September also demonstrated strong sales performance.
- February recorded the lowest combined monthly sales.
- September, November and December were the strongest sales months based on the combined four-year figures.

### Recommendations

- Plan inventory and stock availability in advance for September, November and December.
- Prepare marketing campaigns before historically stronger sales periods.
- Review February sales performance to identify opportunities for improving demand.
- Compare individual-year monthly trends before making seasonal inventory decisions.

## 8. Yearly Sales and Profit Analysis

| Year | Sales | Profit |
|---|---:|---:|
| 2023 | $494,040.21 | $51,684.30 |
| 2024 | $472,993.03 | $62,020.97 |
| 2025 | $613,933.58 | $82,665.20 |
| 2026 | $745,567.53 | $95,926.35 |

### Business Insights

- Sales decreased by approximately 4.26% in 2024 compared with 2023.
- Despite the decrease in sales, profit increased by approximately 20.00% in 2024.
- Sales increased by approximately 29.80% in 2025 compared with 2024.
- Sales increased by approximately 21.44% in 2026 compared with 2025.
- Profit increased in each year across the analysed period.
- 2026 recorded the highest sales and profit during the analysed period.

### Recommendations

- Investigate the factors behind the improvement in profit during 2024 despite lower sales.
- Identify the products, categories and regions contributing to growth in 2025 and 2026.
- Continue monitoring yearly sales and profit margins to evaluate whether growth is sustainable.
- Use historical performance to support future sales and inventory planning.

## 9. Subcategory Profitability Analysis

Some product subcategories generated significantly higher profits than others.

### Most Profitable Subcategories

| Subcategory | Profit |
|---|---:|
| Copiers | $56,093.94 |
| Phones | $45,050.83 |
| Accessories | $41,936.64 |
| Paper | $34,511.51 |
| Binders | $31,426.10 |

### Loss-Making Subcategories

| Subcategory | Profit |
|---|---:|
| Tables | -$17,753.21 |
| Bookcases | -$3,632.07 |
| Supplies | -$1,171.39 |

### Business Insights

- Copiers generated the highest profit among all analysed subcategories.
- Phones and Accessories also contributed significantly to overall profitability.
- Tables recorded the highest loss among the listed subcategories.
- Bookcases and Supplies also generated negative profits.
- Profitability varied considerably across product subcategories.

### Recommendations

- Continue supporting profitable subcategories such as Copiers, Phones and Accessories.
- Investigate the reasons behind losses in Tables, Bookcases and Supplies.
- Review pricing, product costs and discount practices for loss-making products.
- Evaluate whether changes in product pricing or promotional strategies can improve profitability.

## 10. Discount and Profit Analysis

The analysis identified a correlation of approximately -0.219 between Discount and Profit.

### Average Profit by Discount Level

| Discount | Average Profit | Number of Records |
|---|---:|---:|
| 0% | $66.34 | 4,925 |
| 10% | $94.79 | 96 |
| 15% | $27.29 | 52 |
| 20% | $24.58 | 3,706 |
| 30% | -$45.71 | 230 |
| 32% | -$88.56 | 27 |
| 40% | -$111.53 | 207 |
| 45% | -$226.65 | 11 |
| 50% | -$310.70 | 66 |
| 60% | -$41.37 | 149 |
| 70% | -$95.05 | 424 |
| 80% | -$101.55 | 301 |

### Business Insights

- The average profit was positive across discount groups up to 20%.
- Discount groups from 30% to 80% recorded negative average profit.
- The 50% discount group recorded the lowest average profit at -$310.70.
- The 45% discount group also recorded a substantial average loss of -$226.65, although it contained only 11 records.
- The correlation of approximately -0.219 indicates a weak negative relationship between discount and profit.
- Higher discount levels were generally associated with lower average profitability in the analysed dataset.

### Important Interpretation

Correlation does not prove that discounts alone cause losses. Product category, selling price, quantity, product costs and other factors may also influence profitability.

The number of records in each discount group should be considered when interpreting the average profit figures, especially for groups with relatively few records.

### Recommendations

- Review transactions involving discounts of 30% and above.
- Identify which products and categories are most affected by high discounts.
- Evaluate whether additional sales generated by discounts justify their impact on profit.
- Monitor discount performance alongside sales volume and profit margin.
- Avoid making discount decisions based only on sales growth.

## 11. Key Business Findings

The analysis identified the following important findings:

1. The business generated approximately $2.33 million in sales and $292,296.81 in profit.
2. Technology was the highest-performing category in both sales and profit.
3. Furniture had the lowest category profit margin at 2.61%.
4. West recorded the highest regional sales and profit.
5. Central had the lowest regional profit margin at 7.92%.
6. Consumer contributed the highest total sales and profit.
7. Home Office had the highest customer-segment profit margin at 14.02%.
8. November recorded the highest combined monthly sales.
9. 2026 recorded the highest yearly sales and profit.
10. Copiers generated the highest profit among the analysed subcategories.
11. Tables recorded the highest loss among the listed subcategories.
12. Higher discount levels were generally associated with lower average profits.

## 12. Business Recommendations

Based on the findings, the following actions can help improve business performance.

| Area | Recommended Action |
|---|---|
| Technology | Continue supporting high-performing Technology products. |
| Furniture | Review pricing, product costs and discount strategies to improve profitability. |
| Regional Performance | Investigate lower profitability in the Central region. |
| Customer Segments | Retain Consumer customers and explore growth opportunities in Corporate and Home Office. |
| Monthly Sales | Prepare inventory and marketing campaigns before high-sales months. |
| Yearly Performance | Identify factors contributing to improved sales and profit in recent years. |
| Loss-Making Products | Review Tables, Bookcases and Supplies to understand their negative profitability. |
| Discount Strategy | Evaluate high-discount transactions and their impact on profit. |
| Profitable Products | Continue supporting subcategories such as Copiers, Phones and Accessories. |

## 13. Conclusion

This project analysed retail sales and profitability across product categories, regions, customer segments, months, years and product subcategories.

The analysis identified Technology, the West region and Consumer customers as major contributors to business performance.

It also highlighted important areas requiring attention, including low Furniture profitability, weaker performance in the Central region, loss-making product subcategories and the negative association between higher discounts and average profit.

The findings demonstrate how Python, Pandas, NumPy, Excel and Power BI can be used to analyse retail data, identify business trends and develop actionable recommendations.

Overall, this project demonstrates practical skills in data cleaning, exploratory data analysis, KPI calculation, data visualization, dashboard development and business reporting.

## 14. Data Limitations and Notes

- The analysis covers the period from 3 January 2023 to 30 December 2026, based on the dates present in the supplied cleaned dataset.
- The dataset represents the supplied Sample Superstore data and should not automatically be treated as representative of all retail businesses.
- Monthly sales figures are independently rounded to two decimal places. Their displayed sum may differ slightly from total sales because of rounding.
- Profit figures are calculated using the underlying dataset values. Displayed breakdowns may differ from the overall profit by a small amount because of rounding.
- Discount-profit correlation indicates association, not causation.
- Business recommendations are based on the observed dataset and should be validated using additional business information before implementation.