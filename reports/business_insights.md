# Business Insights – Retail Sales and Profitability Analysis

## 1. Introduction

This project focuses on analysing retail sales and profitability data using Python, Excel, SQL and Power BI. The main purpose is to understand the company's sales performance, identify profitable and loss-making areas, and find patterns that can help improve business decisions.

The analysis is based on the `Retail_Sales_Analysis.xlsx` workbook.

## 2. Dataset Overview

The dataset contains 10,194 records and 21 columns.

Important details include:

- Total Orders: 5,111
- Total Customers: 804
- Total Products: 1,862
- Date Range: January 2023 to December 2026
- Duplicate Records: 0
- Missing Values: 9,983 in the Postal Code column

The missing postal codes were not replaced with zero because their actual values are unavailable.

## 3. Overall Business Performance

The business generated total sales of **$2,326,534.35** and total profit of **$292,296.81**.

Other important performance indicators are:

- Total Quantity Sold: 38,654
- Total Orders: 5,111
- Total Customers: 804
- Profit Margin: 12.56%
- Average Order Value: $455.20

**Insight:**

The business generated more than $2.3 million in sales and earned approximately $292,296 in profit. The profit margin of 12.56% shows that the business retained around $12.56 as profit for every $100 in sales.

## 4. Sales and Profit by Category

The dataset contains three main product categories.

| Category | Sales | Profit |
|---|---:|---:|
| Furniture | $754,747.76 | $19,730.00 |
| Office Supplies | $731,893.31 | $126,023.44 |
| Technology | $839,893.28 | $146,543.38 |

**Insight:**

Technology generated the highest sales and profit among all three categories. Office Supplies also performed well and generated a good amount of profit.

Furniture generated considerable sales but comparatively low profit. This suggests that the business should review the pricing, discounts and costs associated with Furniture products.

## 5. Regional Sales and Profit Analysis

The business operates across four regions.

| Region | Sales | Profit |
|---|---:|---:|
| West | $739,813.61 | $110,798.82 |
| East | $691,828.17 | $94,883.26 |
| Central | $503,170.67 | $39,865.31 |
| South | $391,721.90 | $46,749.43 |

**Insight:**

The West region performed the best in both sales and profit. The East region also showed strong performance.

The Central region generated more sales than the South region but earned less profit. This indicates that higher sales do not always result in higher profits.

The business should focus on improving profitability in the Central region.

## 6. Customer Segment Analysis

The sales and profit figures for different customer segments are:

| Segment | Sales | Profit |
|---|---:|---:|
| Consumer | $1,170,659.79 | $136,371.45 |
| Corporate | $715,806.13 | $94,249.64 |
| Home Office | $440,068.43 | $61,675.73 |

**Insight:**

The Consumer segment contributed the highest sales and profit. This shows that individual customers are an important part of the business.

The Home Office segment generated lower total sales but had a profit margin of approximately 14.02%, which is higher than the overall business profit margin.

The business can focus on retaining Consumer customers while exploring opportunities to increase sales from Home Office customers.

## 7. Monthly Sales Analysis

Monthly sales were calculated by combining the sales of the same calendar month across all four years.

| Month | Total Sales |
|---|---:|
| January | $96,069.52 |
| February | $59,751.25 |
| March | $210,672.09 |
| April | $138,098.75 |
| May | $158,765.03 |
| June | $153,460.00 |
| July | $149,001.71 |
| August | $161,821.91 |
| September | $308,883.67 |
| October | $207,126.26 |
| November | $352,665.99 |
| December | $330,218.18 |

**Insight:**

November recorded the highest total sales, followed by December and September. February recorded the lowest sales.

Sales were generally stronger during September, November and December. This pattern may indicate increased customer demand during certain periods of the year.

The business can prepare inventory and marketing campaigns in advance for these high-sales months.

## 8. Yearly Sales and Profit Analysis

| Year | Sales | Profit |
|---|---:|---:|
| 2023 | $494,040.21 | $51,684.30 |
| 2024 | $472,993.03 | $62,020.97 |
| 2025 | $613,933.58 | $82,665.20 |
| 2026 | $745,567.53 | $95,926.35 |

**Insight:**

Sales decreased slightly in 2024 compared with 2023, but profit increased.

In 2025, sales increased by approximately 29.80% compared with 2024. In 2026, sales increased by approximately 21.44% compared with 2025.

The highest sales and profit were recorded in 2026.

Overall, the yearly figures show improvement in both sales and profit after 2024.

## 9. Subcategory Profitability Analysis

Some product subcategories generated significantly higher profits than others.

**Most Profitable Subcategories:**

| Subcategory | Profit |
|---|---:|
| Copiers | $56,093.94 |
| Phones | $45,050.83 |
| Accessories | $41,936.64 |
| Paper | $34,511.51 |
| Binders | $31,426.10 |

**Loss-Making Subcategories:**

| Subcategory | Profit |
|---|---:|
| Tables | -$17,753.21 |
| Bookcases | -$3,632.07 |
| Supplies | -$1,171.39 |

**Insight:**

Copiers generated the highest profit, followed by Phones and Accessories.

Tables recorded the highest loss among the listed subcategories. Bookcases and Supplies also generated negative profits.

The business should review the pricing, discounts and costs of these loss-making products. It can also focus on promoting products that consistently generate higher profits.

## 10. Discount and Profit Analysis

The analysis shows a negative correlation of approximately **-0.219** between discount and profit.

Some observations from the discount analysis are:

| Discount | Average Profit |
|---|---:|
| 0% | $66.34 |
| 10% | $94.79 |
| 15% | $27.29 |
| 20% | $24.58 |
| 30% | -$45.71 |
| 50% | -$310.70 |

**Insight:**

The analysis suggests a negative relationship between discounts and profit. Higher discount levels are associated with lower average profits in several discount groups.

For example, the average profit at a 50% discount was negative.

However, correlation does not prove that discounts alone cause losses. Product type, quantity, pricing and other factors may also affect profitability.

The business should review its discount strategy and avoid offering high discounts without checking their impact on profit.

## 11. Key Business Findings

Based on the overall analysis, the following findings were identified:

1. The business generated total sales of $2.32 million and profit of $292,296.81.
2. Technology was the highest-performing category in both sales and profit.
3. The West region generated the highest sales and profit.
4. Consumer customers contributed the largest share of total sales.
5. November recorded the highest combined monthly sales.
6. Sales and profit improved considerably in 2025 and 2026.
7. Copiers generated the highest profit among the analysed subcategories.
8. Tables recorded the highest loss.
9. Higher discount levels were generally associated with lower average profits in several discount groups.
10. Home Office had a profit margin higher than the overall business margin.

## 12. Business Recommendations

Based on the findings, the following actions can help improve business performance:

- **Focus on Technology:** Continue promoting Technology products because they generate the highest sales and profit.
- **Improve Furniture Profitability:** Review product pricing, costs and discount levels in the Furniture category.
- **Strengthen Regional Performance:** Maintain the strong performance of the West region and investigate the lower profitability of the Central region.
- **Retain Consumer Customers:** Introduce suitable offers and customer-retention strategies for the Consumer segment.
- **Prepare for High-Sales Months:** Plan inventory and marketing campaigns before September, November and December.
- **Review Loss-Making Products:** Analyse the costs and pricing of Tables, Bookcases and Supplies.
- **Control Discounts:** Monitor discount levels carefully to avoid reducing profit unnecessarily.
- **Explore Home Office Opportunities:** Look for ways to increase sales from this segment while maintaining its relatively good profit margin.

## 13. Conclusion

This project helped identify important patterns in retail sales and profitability. The analysis showed that Technology products, the West region and the Consumer segment contributed strongly to business performance.

It also identified areas that need improvement, especially Furniture profitability, loss-making subcategories and discount management.

Overall, the project demonstrates how data analysis can help a business understand its performance, identify problems and make better decisions using data.