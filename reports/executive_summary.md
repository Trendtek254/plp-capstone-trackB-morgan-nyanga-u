# PesaPap Growth Analytics
## Executive Summary

**Project:** Fintech and Mobile Money Analytics  
**Dataset:** Synthetic PesaPap Mobile Money Dataset  
**Tools:** Python, Pandas, SQLite, SQL, NumPy and SciPy

### 1. Business Problem

Mobile money platforms need to understand customer activity, product performance, regional transaction patterns and customer conversion to support informed business decisions.

This project analyses a synthetic PesaPap mobile money dataset to demonstrate how data analytics can uncover patterns in customer behaviour and business performance.

The analysis focuses on five key questions:

- Which products contribute the most transaction value?
- Which counties demonstrate the strongest transaction activity?
- How do customer acquisition channels compare?
- What proportion of registered customers make valid transactions?
- Does Group B demonstrate a different conversion rate from Group A?

### 2. Data and Methodology

The project uses a reproducible synthetic dataset generated with Python.

The main dataset contains 12,000 transaction records and 10 columns. Supporting datasets include 3,000 users, 12,000 raw transactions and 3,000 experiment records.

The analysis involved:

- Data cleaning and quality assessment using Pandas.
- Exploratory data analysis and customer segmentation.
- SQL analysis using SQLite.
- KPI calculations and business performance comparisons.
- Chi-square statistical testing of the A/B experiment.

After cleaning, 8,263 valid transactions remained for analysis.

### 3. Key Findings

**Customer Activation**

Out of 3,000 registered customers, 2,716 made at least one valid transaction, representing an activation rate of 90.53%.

**Product Performance**

Send Money recorded the highest transaction volume (2,864) and total transaction value (3,823,065). Bill Pay recorded the highest average transaction value (1,355.33).

**Regional Performance**

Mombasa recorded the highest transaction count (1,844) and total transaction value (2,443,557). Nakuru recorded the highest average transaction value (1,360.77).

**Acquisition Channels**

Search recorded the highest transaction activity, with 2,185 transactions from 743 active customers and a total transaction value of 2,943,194.

**A/B Experiment**

Group B achieved a conversion rate of 13.81%, compared with 10.46% for Group A.

The Chi-square test produced a statistic of 7.8197 and a p-value of 0.00517. This indicates a statistically significant association between experimental group and conversion outcomes. Group B recorded the higher conversion rate.

### 4. Business Recommendations

1. Continue monitoring Send Money as the leading product by transaction count and total value.
2. Investigate regional differences to understand the factors contributing to Mombasa's high transaction activity and Nakuru's higher average transaction value.
3. Review the Search acquisition channel's performance and investigate opportunities to improve Social channel engagement.
4. Explore suitable onboarding and engagement strategies for the 284 registered customers without valid transactions.
5. Further validate the Group B treatment before considering any real-world implementation.

### 5. Limitations

The dataset is synthetic and does not represent actual PesaPap customer activity. Its generated patterns may not reflect real-world customer behaviour.

The A/B experiment demonstrates statistical testing methods but cannot establish actual business effectiveness.

### 6. Conclusion

This project demonstrates how Python, SQL and statistical methods can be combined to investigate mobile money business questions.

The analysis provides insights into customer activation, product performance, regional activity, acquisition channels and conversion outcomes.

It also demonstrates the importance of data quality, statistical reasoning and responsible interpretation when using analytics to support business decisions.

**Data note:** All findings are based on synthetic educational data.
