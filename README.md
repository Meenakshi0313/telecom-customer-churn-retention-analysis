# Telecom Customer Churn & Revenue Risk Analysis

[![Tableau Public](https://img.shields.io/badge/Tableau_Public-Interactive_Dashboard-E97627?style=for-the-badge&logo=tableau&logoColor=white)](https://public.tableau.com/app/profile/meenakshi.singh1303/viz/Telecom_Customer_Churn_Dashboard_17953557265920/2_CustomerIntelligence)
[![Python](https://img.shields.io/badge/Python-Data_Cleaning-3776AB?style=for-the-badge&logo=python&logoColor=white)](scripts/data_cleaning.py)
[![Case Study](https://img.shields.io/badge/Case_Study-View_Summary-334155?style=for-the-badge)](images/case-study-telecom-churn.png)

An end-to-end analytical solution designed to identify key drivers of customer attrition and quantify revenue leakage for a telecommunications provider. Utilizing Python for data preprocessing (`scripts/data_cleaning.py`) and Tableau for interactive business intelligence, this two-page dashboard suite translates **7,043 customer profiles** into actionable executive retention strategies.

🔗 **[Explore the Live Interactive Dashboard on Tableau Public](https://public.tableau.com/app/profile/meenakshi.singh1303/viz/Telecom_Customer_Churn_Dashboard_17953557265920/2_CustomerIntelligence)**  
**Tech Stack:** Python (Data Cleaning & Feature Engineering) · Tableau Desktop / Public

---

## 🎯 Key Business Findings

- **Financial Exposure:** Overall churn sits at **26.54%**, accounting for **$2.86M** in total churn financial loss (Average Monthly Bill: **$64.76**). Early-tenure customers (**0–1 Years**) show the highest attrition at **47.44%**, dropping to **9.51%** for **4+ Years**.
- **High-Risk Segment:** **Fiber Optic** customers (**3,096** core cohort) show a **41.89%** churn rate overall—driving **69.40%** of total Fiber Optic churn concentration—while **Month-to-Month** accounts using **Electronic check** represent the single largest contract/payment vulnerability (**53.18%**).
- **Service Protection Gap:** Customers with **0 Add-Ons** on Fiber Optic lines experience a **63.56%** churn rate, compared to **40.22%** for **1–2 Add-Ons** and **16.14%** for fully bundled (**3–4 Add-Ons**) accounts. Overall **Tech Protection Attachment Rate** is **60.34%**.
- **Pricing Threshold Elasticity:** Churn peaks in the **$70–$90/month** billing tier (**37.95%** churn rate, 1,847 customers) and remains elevated in **$90–$110** (**35.61%**, 1,525 customers) before dropping sharply at **>$110** (**13.70%**, 219 customers).

---

## 🖼️ Dashboard Previews

### Page 1: Executive Overview
*High-level revenue risk tracking (**$2.86M** loss, **26.54%** churn, **7,043** customers), tenure churn decay, contract/payment vulnerability, and realized vs. lost revenue across tenure cohorts.*

<details open>
<summary>🔍 Click here to view Executive Overview Dashboard</summary>

![Executive Overview Dashboard](images/1_Executive_Overview.png)

</details>

### Page 2: Customer Intelligence & Service Penetration
*Granular breakdown of Fiber Optic cohorts (**3,096** customers, **69.40%** churn concentration), tech protection unbundling matrices, price sensitivity elasticity, and high-risk segment heatmaps.*

<details>
<summary>🔍 Click here to view Customer Intelligence Dashboard</summary>

![Customer Intelligence Dashboard](images/2_Customer_Intelligence.png)

</details>

---

## 🧮 Key Calculated Fields & Metric Logic

<details>
<summary>🔍 Click here to view Tableau KPI & Cohort Formulas</summary>

| Metric / Field | Tableau Formula / Logic | Purpose |
| :--- | :--- | :--- |
| **Realized Revenue** | `SUM(IF [Churn] = 'No' THEN [Total Charges] END)` | Cumulative charges from retained (`No`) customers |
| **Churn Financial Loss** | `SUM(IF [Churn] = 'Yes' THEN [Total Charges] END)` | Cumulative charges from churned (`Yes`) customers |
| **Cumulative Churned** | `RUNNING_SUM(COUNTD(IF [Churn] = 'Yes' THEN [Customer ID] END))` | Running cumulative count of churned customers across tenure |
| **Tech Protection Attachment Rate %** | `COUNTD(IF [Online Security] = "Yes" OR [Online Backup] = "Yes" OR [Device Protection] = "Yes" OR [Tech Support] = "Yes" THEN [Customer ID] END) / COUNTD([Customer ID])` | Share of customers with at least one of the four tech protection add-ons |
| **Tech Services Attached** | `(IF [Online Security] = 'Yes' THEN 1 ELSE 0 END) + (IF [Online Backup] = 'Yes' THEN 1 ELSE 0 END) + (IF [Device Protection] = 'Yes' THEN 1 ELSE 0 END) + (IF [Tech Support] = 'Yes' THEN 1 ELSE 0 END)` | Count (0–4) of active tech protection add-ons per customer |
| **Tech Protection Bundle Tier** | `IF [Tech Services Attached] = 0 THEN '0 Add-Ons (Unbundled / Vulnerable)' ELSEIF [Tech Services Attached] <= 2 THEN '1-2 Add-Ons (Partial Protection)' ELSE '3-4 Add-Ons (Fully Bundled)' END` | Categorizes unbundled, partial, and fully bundled protection tiers |

</details>
---

## 📁 Repository Structure

```text
├── data/
│   ├── raw/
│   │   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│   └── processed/
│       └── Clean_Telco_Customer_Churn.csv
├── images/
│   ├── 1_Executive_Overview.png
│   └── 2_Customer_Intelligence.png
├── scripts/
│   └── data_cleaning.py
├── tableau/
│   └── Telco_Customer_Churn_Dashboard.twbx
├── LICENSE
└── README.md
