# 📊 Hillstrom Email Marketing Dataset

> **MineThatData: E-Mail Analytics and Data Mining Challenge**
>
> A randomized retail email marketing experiment designed to evaluate
> campaign effectiveness, incremental sales, and customer targeting strategies.

---

## 📌 Dataset Information

| Attribute | Details |
|:---|:---|
| **Source** | MineThatData: E-Mail Analytics and Data Mining Challenge |
| **Hosted By** | Kevin Hillstrom |
| **Year** | 2008 |
| **Total Customers** | 64,000 |
| **Total Variables** | 12 |
| **Experiment Type** | Randomized Email Marketing Experiment |
| **Observation Period** | 2 weeks following the campaign |

### 🔗 References

- **Original Blog Post:** [MineThatData: E-Mail Analytics and Data Mining Challenge](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html)
- **Dataset:** [Hillstrom - TensorFlow Datasets](https://www.tensorflow.org/datasets/catalog/hillstrom)

### 📥 How to Download

The dataset can be downloaded and saved locally using the Python script:

**[`src/download_data.py`](../src/download_data.py)**

---

## 📖 About the Dataset

This dataset contains **64,000 customers** who last purchased within twelve months.

The customers participated in a randomized email marketing experiment designed to evaluate the effectiveness of promotional campaigns.

### Experimental Design

Customers were randomly assigned to three groups:

| Group | Treatment | Allocation |
|:---|:---|:---:|
| **Treatment 1** | Email campaign featuring Men's merchandise | 1/3 |
| **Treatment 2** | Email campaign featuring Women's merchandise | 1/3 |
| **Control** | No promotional email received | 1/3 |

Customer activity was tracked during the **two weeks following the email campaign**.

---

## 🗂️ Data Dictionary

The dataset contains **12 variables**, categorized into three groups:

1. Historical Customer Attributes (Pre-treatment)
2. Email Campaign Assignment (Treatment)
3. Post-Campaign Customer Activity (Outcomes)

### 1. Historical Customer Attributes

These variables describe customer characteristics and purchasing behavior before the email campaign.

| # | Variable | Description |
|:---:|:---|:---|
| 1 | `recency` | Months since last purchase |
| 2 | `history_segment` | Categorization of dollars spent in the past year |
| 3 | `history` | Actual dollar value spent in the past year |
| 4 | `mens` | Binary indicator (1/0): 1 if the customer purchased Men's merchandise in the past year |
| 5 | `womens` | Binary indicator (1/0): 1 if the customer purchased Women's merchandise in the past year |
| 6 | `zip_code` | Geographic classification: Urban, Suburban, or Rural |
| 7 | `newbie` | Binary indicator (1/0): 1 if the customer is new within the past twelve months |
| 8 | `channel` | Purchasing channels used by the customer in the past year |

### 2. Email Campaign Assignment

The following variable identifies the email campaign assigned to each customer.

| # | Variable | Description |
|:---:|:---|:---|
| 9 | `segment` | Email campaign assigned to the customer |

**Possible values:**

| Segment | Description |
|:---|:---|
| `Mens E-Mail` | Customer received an email featuring Men's merchandise |
| `Womens E-Mail` | Customer received an email featuring Women's merchandise |
| `No E-Mail` | Customer did not receive a promotional email (Control) |

### 3. Post-Campaign Customer Activity

These variables describe customer behavior during the **two weeks following the email campaign**.

| # | Variable | Description |
|:---:|:---|:---|
| 10 | `visit` | Binary indicator (1/0): 1 if the customer visited the website |
| 11 | `conversion` | Binary indicator (1/0): 1 if the customer purchased merchandise |
| 12 | `spend` | Actual dollars spent during the two-week observation period |

---

## 🔍 Sample Data

Below are three sample records from the dataset.

| channel | conversion | history | history_segment | mens | newbie | recency | segment | spend | visit | womens | zip_code |
|:---|:---:|---:|:---|:---:|:---:|---:|:---|---:|:---:|:---:|:---|
| Multichannel | 0 | 328.16 | 3) $200 - $350 | 0 | 0 | 3 | Mens E-Mail | 0.0 | 0 | 1 | Urban |
| Web | 0 | 70.86 | 1) $0 - $100 | 1 | 0 | 9 | No E-Mail | 0.0 | 0 | 0 | Rural |
| Phone | 0 | 94.25 | 1) $0 - $100 | 1 | 1 | 12 | No E-Mail | 0.0 | 0 | 0 | Surburban |

---

## 🎯 Key Business Questions

The original challenge focuses on evaluating email marketing effectiveness and identifying opportunities to improve customer targeting.

### 📈 1. Campaign Effectiveness

**Q1.** Which email campaign performed the best, the Men's version or the Women's version?

**Q2.** How much incremental sales per customer did the Men's version of the email campaign drive? How much incremental sales per customer did the Women's version drive?

**Q3.** Did the campaigns perform differently when measured across different metrics, such as:
- Website Visitors
- Conversion
- Total Spend

### 👥 2. Customer Targeting & Segmentation

**Q4.** If you could only send an email campaign to the best **10,000 customers**, which customers would receive the campaign? Why?

**Q5.** If you had to eliminate **10,000 customers** from receiving an email campaign, which customers would you suppress? Why?

**Q6.** Did the Men's version of the email campaign perform differently from the Women's version across various customer segments?

### 💡 3. Marketing Strategy & Insights

**Q7.** Did you observe any anomalies or unexpected findings?

**Q8.** Which audience would you target with the Men's version versus the Women's version, given the results of the test?

What data supports your recommendation?

---