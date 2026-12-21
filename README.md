# 📊 Telecom Customer Churn & Revenue Risk Analysis

> An Interactive Two-Page Tableau Suite & Python Data Pipeline

[![Tableau Public](https://img.shields.io/badge/Tableau_Public-Interactive_Dashboard-E97627?style=for-the-badge&logo=tableau&logoColor=white)](https://public.tableau.com/app/profile/meenakshi.singh1303/viz/Telecom_Customer_Churn_Dashboard_17953557265920/2_CustomerIntelligence)
[![Python Script](https://img.shields.io/badge/Python_Pipeline-Data_Cleaning--3776AB?style=for-the-badge&logo=python&logoColor=white)](scripts/data_cleaning.py)
[![Case Study](https://img.shields.io/badge/Case%20Study-View%20Summary-2C3E50?style=for-the-badge&logo=readme&logoColor=white)](images/case-study-telecom.png)


---

## 📌 Executive Summary

This project delivers an end-to-end analytical solution designed to identify key drivers of customer attrition and quantify revenue leakage for a telecommunications provider. Utilizing Python for data preprocessing (`scripts/data_cleaning.py`) and Tableau for interactive business intelligence, this two-page dashboard suite translates **7,043** customer profiles into actionable executive retention strategies.

---

## 🎯 Key Business Findings

* **Financial Exposure:** Overall churn sits at **26.54%**, accounting for **$2.86M** in total churn financial loss alongside realized revenue across tenure cohorts.
* **High-Risk Segment:** **Fiber Optic** customers show a **41.89%** churn rate overall, with high-risk segments reaching a **69.40%** Fiber Optic churn concentration.
* **Service Protection Gap:** Customers with **0 Tech Protection add-ons** experience a **63.56%** churn rate on Fiber Optic lines, compared to **16.14%** for fully bundled (`3-4 Add-Ons`) accounts.
* **Pricing Threshold Elasticity:** Churn peaks in the **$70–$90/month** billing tier (**37.95%** churn rate) and remains elevated in **$90–$110** (**35.61%**) before dropping at **>$110** (**13.70%**.

---

## 🖼️ Dashboard Previews

### Page 1: Executive Overview
*High-level revenue risk tracking, hazard rate curves, contract/payment vulnerability, and realized vs. lost revenue across tenure cohorts.*

<details>
<summary>🔍 Click here to view Executive Overview Dashboard</summary>

![Page 1: Executive Overview](images/1_Executive_Overview.png)

</details>

### Page 2: Customer Intelligence & Service Penetration
*Granular breakdown of Fiber Optic cohorts, tech protection unbundling matrices, price sensitivity elasticity, and high-risk segment heatmaps.*

<details>
<summary>🔍 Click here to view Customer Intelligence Dashboard</summary>

![Page 2: Customer Intelligence & Service Penetration](images/2_Customer_Intelligence.png)

</details>

---

## 🧮 Key Calculated Fields & Metric Logic

<details>
<summary>🔍 Click here to view Tableau KPI & Cohort Formulas</summary>

| Metric / Field | Tableau Formula / Logic | Purpose |
| :--- | :--- | :--- |
| **Realized Revenue** | `SUM(IF [Churn] = 'No' THEN [Total Charges] END)` | Cumulative charges from retained (`No`) customers |
| **Churn Financial Loss** | `SUM(IF [Churn] = 'Yes' THEN [Total Charges] END)` | Cumulative charges from churned (`Yes`) customers |
| **Total Active Cohort** | `{ FIXED : COUNTD([Customer ID]) }` | Cohort baseline count (respects context filters when applied) |
| **Cumulative Churned** | `RUNNING_SUM(COUNTD(IF [Churn] = 'Yes' THEN [Customer ID] END))` | Running cumulative count of churned customers across tenure |
| **Cumulative Retention Rate %** | `1 - ([Cumulative Churned] / MAX([Total Active Cohort]))` | Cumulative share of cohort retained across tenure |
| **MoM Churn Hazard Rate %** | `COUNTD(IF [Churn] = 'Yes' THEN [Customer ID] END) / MAX([Total Active Cohort])` | Monthly churned customer share relative to cohort baseline |
| **Tech Protection Attachment Rate %** | `COUNTD(IF [Online Security] = "Yes" OR [Online Backup] = "Yes" OR [Device Protection] = "Yes" OR [Tech Support] = "Yes" THEN [Customer ID] END) / COUNTD([Customer ID])` | Share of customers with at least one of the four tech protection add-ons |
| **Tech Services Attached** | `(IF [Online Security] = 'Yes' THEN 1 ELSE 0 END) + (IF [Online Backup] = 'Yes' THEN 1 ELSE 0 END) + (IF [Device Protection] = 'Yes' THEN 1 ELSE 0 END) + (IF [Tech Support] = 'Yes' THEN 1 ELSE 0 END)` | Count (`0`–`4`) of active tech protection add-ons per customer |
| **Tech Protection Bundle Tier** | `IF [Tech Services Attached] = 0 THEN '0 Add-Ons (Unbundled / Vulnerable)' ELSEIF [Tech Services Attached] <= 2 THEN '1-2 Add-Ons (Partial Protection)' ELSE '3-4 Add-Ons (Fully Bundled)' END` | Categorizes unbundled, partial, and fully bundled protection tiers |

</details>

---

## 🏗️ Data Architecture & Pipeline

```text
├── assets/                                  # High-resolution dashboard screenshots
│   ├── 1_Executive_Overview.png            
│   └── 2_Customer_Intelligence.png         
├── data/                                    # Raw and transformed dataset files
│   ├── raw/                                
│   │   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│   └── processed/                         
│       └── Clean_Telco_Customer_Churn.csv  
├── docs/                                    # Executive PDF documentation
│   └── Telco_Churn_Portfolio.pdf
│   └── Telco_Customer_Churn_Dashboard.twbx  # Packaged Tableau Workbook file
├── scripts/                                 # Data cleaning & feature engineering scripts
│   └── data_cleaning.py
├── LICENSE                                  # MIT License
└── README.md                                # Project documentation
```
