# Business Insights – Retail Sales and Profitability Analysis

## 1. Introduction

This project analyses retail sales and profitability data to understand business performance, identify profitable product categories, evaluate regional performance and discover areas that need improvement.

The analysis was performed using Python, Pandas, NumPy, Microsoft Excel and Power BI.

The main objective is to convert raw retail data into meaningful business insights that can support better decision-making.

## 2. Dataset Overview

The analysis is based on the Sample Superstore dataset.

| Dataset Information | Value |
|---|---:|
| Total Records | 10,194 |
| Total Columns | 21 |
| Total Orders | 5,111 |
| Total Customers | 804 |
| Unique Products (Product ID) | 1,862 |
| Date Range | Jan 2023 – Dec 2026 |
| Duplicate Records | 0 |
| Missing Postal Codes | 9,983 |

**Data Quality Observation:**

The dataset contains 9,983 missing values in the Postal Code column. These values remain missing in the current cleaned CSV because their actual postal codes are unavailable. No duplicate records were found.

## 3. Overall Business Performance

The business generated total sales of **$2,326,534.35** and total profit of **$292,296.81**.

### Key Performance Indicators

| KPI | Value |
|---|---:|
| Total Sales | $2,326,534.35 |
| Total Profit | $292,296.81 |
| Total Quantity Sold | 38,654 |
| Total Orders | 5,111 |
| Total Customers | 804 |
| Profit Margin | 12.56% |
| Average Order Value | $455.20 |
| Average Discount | 15.54% |

**Business Insight:**

The business generated more than $2.32 million in sales with a profit margin of 12.56%. This means the business earned approximately $12.56 in profit for every $100 in sales.

The results show a positive overall business performance, although profitability can be improved in certain product categories and regions.

## 4. Sales and Profit by Category

The dataset contains three main product categories.

| Category | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Furniture | $754,747.76 | $19,730.00 | 2.61% |
| Office Supplies | $731,893.31 | $126,023.44 | 17.22% |
| Technology | $839,893.28 | $146,543.38 | 17.45% |

**Business Insights:**

- Technology generated the highest sales and profit among all three categories.
- Office Supplies generated slightly lower sales than Furniture but significantly higher profit.
- Furniture had a profit margin of only 2.61%, which is much lower than the other categories.
- Furniture profitability needs attention despite its considerable sales contribution.

**Recommendation:**

The business should continue focusing on Technology and Office Supplies while reviewing the pricing, discount strategies and costs associated with Furniture products.

## 5. Regional Sales and Profit Analysis

The business operates across four regions.

| Region | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| West | $739,813.61 | $110,798.82 | 14.98% |
| East | $691,828.17 | $94,883.26 | 13.71% |
| Central | $503,170.67 | $39,865.31 | 7.92% |
| South | $391,721.90 | $46,749.43 | 11.93% |

**Business Insights:**

- West recorded the highest sales and profit.
- East also showed strong overall performance.
- Central generated more sales than South but earned less profit.
- Central had the lowest profit margin among all four regions.

**Recommendation:**

The business should maintain its performance in the West and East regions while investigating the reasons behind lower profitability in the Central region.

## 6. Customer Segment Analysis

The sales and profit performance of different customer segments is shown below.

| Segment | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Consumer | $1,170,659.79 | $136,371.45 | 11.65% |
| Corporate | $715,806.13 | $94,249.64 | 13.17% |
| Home Office | $440,068.43 | $61,675.73 | 14.02% |

**Business Insights:**

- Consumer contributed the highest sales and total profit.
- Corporate generated a higher profit margin than Consumer.
- Home Office generated the lowest sales but had the highest profit margin.
- Consumer customers are an important contributor to overall revenue.

**Recommendation:**

The business should focus on retaining Consumer customers while exploring opportunities to increase sales from Corporate and Home Office customers.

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
| August | $161,821.92 |
| September | $308,883.67 |
| October | $207,126.26 |
| November | $352,665.99 |
| December | $330,218.18 |

**Business Insights:**

- November recorded the highest combined monthly sales.
- December recorded the second-highest sales.
- September also showed strong sales performance.
- February recorded the lowest combined monthly sales.

**Recommendation:**

The business should prepare inventory and marketing campaigns in advance for September, November and December to take advantage of periods with higher sales.

## 8. Yearly Sales and Profit Analysis

| Year | Sales | Profit |
|---|---:|---:|
| 2023 | $494,040.21 | $51,684.30 |
| 2024 | $472,993.03 | $62,020.97 |
| 2025 | $613,933.58 | $82,665.20 |
| 2026 | $745,567.53 | $95,926.35 |

**Business Insights:**

- Sales decreased by approximately 4.26% in 2024 compared with 2023.
- Despite lower sales in 2024, profit increased by approximately 20%.
- Sales increased by approximately 29.80% in 2025.
- Sales increased by approximately 21.44% in 2026.
- 2026 recorded the highest sales and profit during the analysed period.

**Recommendation:**

The business should identify the factors contributing to the improvement in sales and profitability after 2024 and use those findings to support future growth.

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

**Business Insights:**

- Copiers generated the highest profit among all subcategories.
- Phones and Accessories also contributed significantly to total profit.
- Tables recorded the highest loss.
- Bookcases and Supplies also generated negative profits.

**Recommendation:**

The business should review the pricing, costs and discount strategies of loss-making subcategories, particularly Tables. It should also continue supporting products that generate higher profits.

## 10. Discount and Profit Analysis

The analysis identified a negative correlation of approximately **-0.219** between discount and profit.

### Average Profit by Discount

| Discount | Average Profit |
|---|---:|
| 0% | $66.34 |
| 10% | $94.79 |
| 15% | $27.29 |
| 20% | $24.58 |
| 30% | -$45.71 |
| 50% | -$310.70 |

**Business Insights:**

- Lower discount levels generally showed better average profitability than several higher discount levels.
- Average profit became negative at discount levels of 30% and above in the listed groups.
- The 50% discount group recorded an average loss of $310.70.
- The negative correlation suggests that higher discounts are generally associated with lower profits.

However, correlation does not prove that discounts alone cause losses. Product type, pricing, quantity and other factors may also influence profitability.

**Recommendation:**

The business should carefully review high-discount transactions and evaluate whether discounts are generating enough additional sales to justify their impact on profit.

## 11. Key Business Findings

Based on the analysis, the following findings were identified:

1. The business generated $2.32 million in sales and $292,296.81 in profit.
2. Technology was the highest-performing category in both sales and profit.
3. Furniture had the lowest category profit margin at 2.61%.
4. West recorded the highest regional sales and profit.
5. Central had the lowest regional profit margin at 7.92%.
6. Consumer contributed the highest total sales and profit.
7. Home Office had the highest customer-segment profit margin at 14.02%.
8. November recorded the highest combined monthly sales.
9. 2026 recorded the highest yearly sales and profit.
10. Copiers generated the highest profit among the analysed subcategories.
11. Tables recorded the highest subcategory loss.
12. Higher discount levels were generally associated with lower average profits.

## 12. Business Recommendations

Based on the findings, the following actions can help improve business performance:

- **Focus on Technology:** Continue promoting Technology products because they generate the highest sales and profit.
- **Improve Furniture Profitability:** Review pricing, costs and discount strategies to improve the low profit margin.
- **Strengthen Regional Performance:** Maintain the strong performance of West and East while investigating lower profitability in Central.
- **Retain Consumer Customers:** Focus on customer retention while exploring growth opportunities in Corporate and Home Office segments.
- **Prepare for High-Sales Months:** Plan inventory and marketing campaigns before September, November and December.
- **Review Loss-Making Products:** Investigate the reasons behind losses in Tables, Bookcases and Supplies.
- **Control Discounts:** Evaluate high-discount transactions to protect overall profitability.
- **Promote Profitable Products:** Continue supporting subcategories such as Copiers, Phones and Accessories.

## 13. Conclusion

This project helped analyse retail sales and profitability across different categories, regions, customer segments and product subcategories.

The analysis showed that Technology products, the West region and Consumer customers contributed significantly to business performance.

It also identified important areas for improvement, including Furniture profitability, Central region performance, loss-making subcategories and high discount levels.

Overall, the project demonstrates how Python, Excel and Power BI can be used to transform retail data into meaningful business insights and support better business decisions.