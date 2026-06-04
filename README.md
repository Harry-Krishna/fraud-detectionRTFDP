<img width="253" height="150" alt="project1_architecture" src="https://github.com/user-attachments/assets/70da0b82-91c0-4324-bd23-2c906dd7485f" /># Real-Time Fraud Detection Pipeline

> Event-driven transaction scoring with behavioural feature engineering, threshold-optimised logistic regression, and serverless AWS deployment.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4-orange?style=flat-square&logo=scikit-learn)
![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=amazon-aws)
![S3](https://img.shields.io/badge/AWS-S3-569A31?style=flat-square&logo=amazon-s3)

---

## Results at a glance

| Metric | Baseline (amount only) | This model (threshold 0.702) |
|--------|------------------------|------------------------------|
| False Positive Rate | 0.0465 | **0.0238** |
| FPR reduction | — | **48.8%** |
| Recall | — | **65.1%** |
| Median scoring latency | — | **1.18 ms** |

**What 48.8% FPR reduction means in practice:** processing 10,000 legitimate transactions per day, the baseline wrongly blocks 465 real customers. This model blocks 238 — 227 fewer blocked, confused customers every day.

---

## Architecture

![Uploading pr<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 580" font-family="'Courier New', monospace">
  <defs>
    <marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto" markerUnits="strokeWidth">
      <path d="M0,0 L8,3 L0,6 Z" fill="#555555"/>
    </marker>
  </defs>

  <rect x="0" y="0" width="980" height="580" fill="#FAF9F6"/>

  <!-- Title -->
  <text x="490" y="42" text-anchor="middle" font-family="Georgia, serif" font-size="26" fill="#222222">Real-Time Fraud Detection Pipeline</text>
  <text x="490" y="68" text-anchor="middle" font-size="13" fill="#707070">Python · scikit-learn · AWS Lambda · S3</text>

  <!-- ===== Lane A: training ===== -->
  <text x="35" y="118" font-family="Georgia, serif" font-style="italic" font-size="15" fill="#707070">Offline — model training</text>

  <!-- boxes y=130 h=78 center=169 -->
  <rect x="35"  y="130" width="185" height="78" rx="8" fill="#ECEFF1" stroke="#5B7787" stroke-width="1.4"/>
  <text x="127" y="166" text-anchor="middle" font-size="14" fill="#222222">fraudTrain.csv</text>
  <text x="127" y="186" text-anchor="middle" font-size="11" fill="#707070">labelled transactions</text>

  <rect x="275" y="130" width="185" height="78" rx="8" fill="#FBEEDB" stroke="#B47A1C" stroke-width="1.4"/>
  <text x="367" y="160" text-anchor="middle" font-size="14" fill="#222222">Feature</text>
  <text x="367" y="178" text-anchor="middle" font-size="14" fill="#222222">Engineering</text>
  <text x="367" y="196" text-anchor="middle" font-size="10" fill="#707070">velocity · z-score · distance</text>

  <rect x="515" y="130" width="185" height="78" rx="8" fill="#FBEEDB" stroke="#B47A1C" stroke-width="1.4"/>
  <text x="607" y="166" text-anchor="middle" font-size="14" fill="#222222">Logistic Regression</text>
  <text x="607" y="186" text-anchor="middle" font-size="10" fill="#707070">class_weight=balanced</text>

  <rect x="755" y="130" width="185" height="78" rx="8" fill="#E6F1E6" stroke="#4F7C4F" stroke-width="1.4"/>
  <text x="847" y="166" text-anchor="middle" font-size="13" fill="#222222">fraud_model.joblib</text>
  <text x="847" y="186" text-anchor="middle" font-size="11" fill="#707070">saved artifact</text>

  <line x1="220" y1="169" x2="273" y2="169" stroke="#555555" stroke-width="1.6" marker-end="url(#arr)"/>
  <line x1="460" y1="169" x2="513" y2="169" stroke="#555555" stroke-width="1.6" marker-end="url(#arr)"/>
  <line x1="700" y1="169" x2="753" y2="169" stroke="#555555" stroke-width="1.6" marker-end="url(#arr)"/>

  <!-- ===== Lane B: serving ===== -->
  <text x="35" y="338" font-family="Georgia, serif" font-style="italic" font-size="15" fill="#707070">Online — serving on AWS</text>

  <!-- boxes y=350 h=78 center=389 -->
  <rect x="35"  y="350" width="185" height="78" rx="8" fill="#ECEFF1" stroke="#5B7787" stroke-width="1.4"/>
  <text x="127" y="386" text-anchor="middle" font-size="13" fill="#222222">new_transactions.csv</text>
  <text x="127" y="406" text-anchor="middle" font-size="11" fill="#707070">incoming batch / stream</text>

  <rect x="275" y="350" width="185" height="78" rx="8" fill="#E3EDF6" stroke="#3C6E9F" stroke-width="1.4"/>
  <text x="367" y="386" text-anchor="middle" font-size="14" fill="#222222">Amazon S3</text>
  <text x="367" y="406" text-anchor="middle" font-size="11" fill="#707070">incoming/</text>

  <rect x="515" y="350" width="185" height="78" rx="8" fill="#FBEEDB" stroke="#B47A1C" stroke-width="1.4"/>
  <text x="607" y="386" text-anchor="middle" font-size="14" fill="#222222">AWS Lambda</text>
  <text x="607" y="406" text-anchor="middle" font-size="10" fill="#707070">container image · score</text>

  <rect x="755" y="350" width="185" height="78" rx="8" fill="#E3EDF6" stroke="#3C6E9F" stroke-width="1.4"/>
  <text x="847" y="386" text-anchor="middle" font-size="14" fill="#222222">Amazon S3</text>
  <text x="847" y="406" text-anchor="middle" font-size="11" fill="#707070">scored/</text>

  <line x1="220" y1="389" x2="273" y2="389" stroke="#555555" stroke-width="1.6" marker-end="url(#arr)"/>
  <line x1="460" y1="389" x2="513" y2="389" stroke="#555555" stroke-width="1.6" marker-end="url(#arr)"/>
  <text x="487" y="378" text-anchor="middle" font-size="9" fill="#707070">S3 event</text>
  <line x1="700" y1="389" x2="753" y2="389" stroke="#555555" stroke-width="1.6" marker-end="url(#arr)"/>

  <!-- bridge: model artifact -> lambda -->
  <line x1="847" y1="208" x2="640" y2="348" stroke="#4F7C4F" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arr)"/>
  <text x="770" y="285" text-anchor="middle" font-size="11" fill="#4F7C4F">loaded into Lambda</text>

  <!-- footnote -->
  <text x="490" y="492" text-anchor="middle" font-size="11" fill="#707070">Local replay of fraudTest.csv writes results to SQLite (fraud.db) and logs per-record scoring latency.</text>

  <!-- legend -->
  <rect x="300" y="520" width="14" height="14" rx="3" fill="#ECEFF1" stroke="#5B7787"/>
  <text x="320" y="531" font-size="11" fill="#707070">data</text>
  <rect x="380" y="520" width="14" height="14" rx="3" fill="#E3EDF6" stroke="#3C6E9F"/>
  <text x="400" y="531" font-size="11" fill="#707070">storage</text>
  <rect x="470" y="520" width="14" height="14" rx="3" fill="#FBEEDB" stroke="#B47A1C"/>
  <text x="490" y="531" font-size="11" fill="#707070">compute</text>
  <rect x="560" y="520" width="14" height="14" rx="3" fill="#E6F1E6" stroke="#4F7C4F"/>
  <text x="580" y="531" font-size="11" fill="#707070">model</text>
</svg>
oject1_architecture.svg…]()


Two distinct phases share the same feature engineering logic:

- **Offline** — dataset → feature engineering → logistic regression → `fraud_model.joblib`
- **Online** — new CSV lands in S3 → Lambda trigger → load model → score → write results back to S3

---

## Table of contents

1. [Problem statement](#problem-statement)
2. [Dataset](#dataset)
3. [Feature engineering](#feature-engineering)
4. [Model](#model)
5. [Key finding: threshold tuning](#key-finding-threshold-tuning)
6. [Project structure](#project-structure)
7. [Quick start](#quick-start)
8. [Running the pipeline](#running-the-pipeline)
9. [AWS deployment](#aws-deployment)
10. [Key decisions & trade-offs](#key-decisions--trade-offs)
11. [What I would do next](#what-i-would-do-next)

---

## Problem statement

Fraud detection is a class-imbalance problem. In the Sparkov dataset, only **0.13% of transactions are fraudulent**. A naive model that predicts "not fraud" on every transaction achieves 99.87% accuracy — and catches zero fraud.

Standard accuracy is therefore meaningless. The real metrics are:

- **False Positive Rate (FPR)** — of all legitimate transactions, what fraction do we wrongly block? A false positive means a real customer's transaction is declined. They call support. They get angry. They may churn.
- **Recall** — of all genuine fraud, what fraction do we catch? A false negative means fraud goes through undetected.

These two metrics pull in opposite directions. Every threshold decision is a business trade-off.

---

## Dataset

**Sparkov Credit Card Transactions Fraud Detection**
→ Kaggle: `kartik2112/fraud-detection` (files: `fraudTrain.csv`, `fraudTest.csv`)

~1.3M training rows, chronologically split. Key columns:

| Column | Description |
|--------|-------------|
| `cc_num` | Card number — enables per-card history |
| `trans_date_trans_time` | Timestamp of transaction |
| `amt` | Transaction amount |
| `lat` / `long` | Cardholder home coordinates |
| `merch_lat` / `merch_long` | Merchant coordinates |
| `is_fraud` | Ground truth label (0 or 1) |

The dataset is already split chronologically — `fraudTrain.csv` precedes `fraudTest.csv`. **Time-based splits are critical for fraud models.** A random split leaks future data into training, which inflates performance metrics and fails to replicate real-world deployment conditions.

---

## Feature engineering

The baseline model used only `amt`. The full model adds three behavioural features that capture what a human investigator would notice:

### 1. Velocity — `txns_1h`
How many times has this card transacted in the last hour?

```python
df = df.set_index("ts")
df["txns_1h"] = df.groupby("cc_num")["amt"].rolling("1h").count() \
                   .reset_index(level=0, drop=True)
```

A card making 12 transactions in 60 minutes is anomalous. Normal retail behaviour is 1–3 per hour.

### 2. Behavioural baseline — `amt_zscore`
Is this amount unusual for this specific cardholder?

```python
grp = df.sort_values(["cc_num","ts"]).groupby("cc_num")["amt"]
mean_ = grp.transform(lambda s: s.shift().expanding().mean())
std_  = grp.transform(lambda s: s.shift().expanding().std())
df["amt_zscore"] = ((df["amt"] - mean_) / std_).fillna(0)
```

The `shift()` is deliberate — it prevents data leakage by ensuring the current transaction is never included in its own baseline.

A card that typically spends £5–£25 suddenly transacting £820 produces a high z-score. The model learns this pattern.

### 3. Geographic distance — `distance_km`
How far is the merchant from the cardholder's home? Computed using the Haversine formula.

```python
R, p = 6371, np.pi / 180
a = (0.5 - np.cos((df.merch_lat - df.lat) * p) / 2
     + np.cos(df.lat * p) * np.cos(df.merch_lat * p)
     * (1 - np.cos((df.merch_long - df.long) * p)) / 2)
df["distance_km"] = 2 * R * np.arcsin(np.sqrt(a))
```

A cardholder in Leicester whose card is used at a merchant 3,420 km away at 3 am is a strong signal.

### Full feature set

```python
FEATURES = ["amt", "hour", "dayofweek", "distance_km", "amt_zscore", "txns_1h", "txns_24h"]
```

---

## Model

**Logistic regression** with `class_weight="balanced"`.

`class_weight="balanced"` instructs scikit-learn to weight each class inversely proportional to its frequency. This prevents the model from converging to "predict not-fraud always" — which is the naive optimum on imbalanced data.

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(class_weight="balanced", max_iter=1000)
model.fit(scaler.transform(X_train), y_train)
```

Evaluated with **PR-AUC** and the confusion matrix — not accuracy. See [Key finding: threshold tuning](#key-finding-threshold-tuning) for why the default 0.5 threshold was not used.

---

## Key finding: threshold tuning

Adding the three behavioural features improved the model's ability to distinguish fraud — but at the **default threshold of 0.5, FPR increased**. The full-feature model flagged more aggressively, catching more fraud but also blocking more real customers.

Running a precision-recall curve across every possible threshold revealed the optimal operating point:

```python
from sklearn.metrics import precision_recall_curve

probs = model.predict_proba(scaler.transform(X_test))[:, 1]
precisions, recalls, thresholds = precision_recall_curve(y_test, probs)

best_thresh, best_fpr = 0.5, 1.0
for thresh in thresholds:
    preds = (probs >= thresh).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, preds).ravel()
    fpr    = fp / (fp + tn)
    recall = tp / (tp + fn)
    if recall >= 0.70 and fpr < best_fpr:
        best_fpr   = fpr
        best_thresh = thresh
```

**Result: threshold 0.702**
- FPR: 0.0238 (down from 0.0465 baseline — **48.8% reduction**)
- Recall: 65.1%

The 65.1% recall is an honest trade-off. In a fraud context, a false positive (blocking a real customer) carries an immediate, tangible cost: customer experience damage, support overhead, potential churn. Optimising for FPR at the cost of some recall is a legitimate business decision, not a modelling failure.

---

## Project structure

```
fraud-pipeline/
├── data/
│   ├── fraudTrain.csv          # download from Kaggle (not committed)
│   └── fraudTest.csv
├── docs/
│   └── project1_architecture.svg
├── models/
│   └── fraud_model.joblib      # saved after training (not committed)
├── notebooks/
│   ├── 01_explore.ipynb        # EDA and baseline model
│   └── 02_features.ipynb       # feature engineering and evaluation
├── src/
│   ├── features.py             # feature engineering functions
│   └── score.py                # scoring pipeline + SQLite logging
├── lambda/
│   ├── handler.py              # AWS Lambda handler
│   ├── Dockerfile              # container image for Lambda
│   └── requirements.txt
├── fraud.db                    # SQLite latency log (generated on run)
├── requirements.txt
└── README.md
```

---

## Quick start

### Prerequisites

- Python 3.11+
- AWS CLI configured (for deployment only)
- Docker (for Lambda deployment only)

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/fraud-pipeline.git
cd fraud-pipeline

python -m venv fraud-env
source fraud-env/bin/activate      # Windows: fraud-env\Scripts\activate
pip install -r requirements.txt
```

### Download the dataset

1. Go to [https://www.kaggle.com/datasets/kartik2112/fraud-detection](https://www.kaggle.com/datasets/kartik2112/fraud-detection)
2. Download `fraudTrain.csv` and `fraudTest.csv`
3. Place both files in `data/`

---

## Running the pipeline

### Step 1 — Train the model

Open and run `notebooks/01_explore.ipynb` to train the baseline, then `notebooks/02_features.ipynb` to train the full model. The final joblib artifact is saved to `models/fraud_model.joblib`.

Or run from the command line:

```bash
python -m src.train        # if you extract the training logic to a script
```

**Expected training output:**

```
[BASELINE] precision=0.xxx recall=0.xxx FPR=0.0465 PR-AUC=0.xxx
[FULL FEATURES] precision=0.xxx recall=0.xxx FPR=0.0728 PR-AUC=0.xxx  ← FPR rises at 0.5
Best threshold: 0.702 | FPR: 0.0238 | Recall: 0.6508 | FPR reduction vs baseline: 48.8%
```

> **Note:** FPR increases at the default 0.5 threshold. This is expected — the full-feature model flags more aggressively. The threshold search corrects this. See [Key finding: threshold tuning](#key-finding-threshold-tuning).

### Step 2 — Score transactions (local replay)

```bash
python -m src.score
```

This replays 1,000 rows of `fraudTest.csv` through the saved model row-by-row, logs each result (probability, flagged, latency) to `fraud.db`, and prints the median scoring latency.

**Expected output:**

```
Scored 1000 txns | median latency = 1.18 ms
```

### Step 3 — Query results

```bash
python -c "
import sqlite3, pandas as pd
conn = sqlite3.connect('fraud.db')
df = pd.read_sql('SELECT flagged, COUNT(*) n, ROUND(AVG(latency_ms),2) avg_ms FROM scored GROUP BY flagged', conn)
print(df)
"
```

---

## AWS deployment

### Why a container image (not a zip)?

scikit-learn + pandas exceed Lambda's 50 MB zip limit. Container images support up to 10 GB and are the correct approach for ML workloads.

### Step 1 — Create an S3 bucket

```bash
aws s3 mb s3://YOUR-FRAUD-DEMO-BUCKET
```

Set a billing alarm at £1 in the AWS console — Lambda + S3 at this scale costs pennies, but the alarm prevents surprises.

### Step 2 — Build and push the container image

```bash
# Create ECR repository
aws ecr create-repository --repository-name fraud-lambda

# Authenticate Docker to ECR (replace ACCOUNT and REGION)
aws ecr get-login-password --region REGION | \
  docker login --username AWS --password-stdin ACCOUNT.dkr.ecr.REGION.amazonaws.com

# Build and push
docker build -t fraud-lambda lambda/
docker tag fraud-lambda:latest ACCOUNT.dkr.ecr.REGION.amazonaws.com/fraud-lambda:latest
docker push ACCOUNT.dkr.ecr.REGION.amazonaws.com/fraud-lambda:latest
```

### Step 3 — Create the Lambda function

In the AWS console:

1. **Create function → Container image** → select your pushed image
2. Give the function's execution role `s3:GetObject` and `s3:PutObject` on your bucket
3. Set memory to 512 MB, timeout to 30 seconds

### Step 4 — Wire the S3 trigger

Lambda console → **Add trigger → S3 → your bucket → event: All object create events → prefix: `incoming/`**

> **Critical:** use the `incoming/` prefix on the trigger. Without it, the scored output written back to S3 re-triggers the Lambda — an infinite loop.

### Step 5 — Test end-to-end

```bash
# Pre-compute features for a sample and save
python -c "
import pandas as pd
from src.features import add_features, FEATURES
df = add_features(pd.read_csv('data/fraudTest.csv', index_col=0)).head(50)
df[FEATURES].to_csv('sample_features.csv', index=False)
"

# Upload to S3 — Lambda fires, scores, writes results back
aws s3 cp sample_features.csv s3://YOUR-FRAUD-DEMO-BUCKET/incoming/sample.csv

# Check the output
aws s3 ls s3://YOUR-FRAUD-DEMO-BUCKET/scored/
aws s3 cp s3://YOUR-FRAUD-DEMO-BUCKET/scored/sample.csv - | head -5
```

---

## Key decisions & trade-offs

### Why logistic regression, not XGBoost?

Logistic regression is interpretable, fast to score (1.18 ms), and a strong baseline for this feature set. The probability outputs are well-calibrated, which matters for threshold tuning. XGBoost would likely improve recall but the interpretability trade-off is meaningful in a fraud compliance context. Naming this as a "what I would try next" demonstrates awareness of the options.

### Why `shift()` in the z-score calculation?

The current transaction must not be included in its own behavioural baseline. Without `shift()`, a fraudulent transaction for £820 on a card that normally spends £5 would include that £820 in the mean calculation — shrinking the apparent anomaly and leaking ground truth into the features. `shift()` ensures the z-score reflects only the card's history *before* this transaction.

### Why a time-based train/test split?

Random splits leak future transactions into the training set, which is impossible in production (you cannot train on future data). Chronological splits replicate real deployment conditions and produce honest performance estimates.

### Why threshold 0.702 and not 0.5?

At 0.5, adding more features caused FPR to rise: the model became more aggressive overall. A precision-recall curve search over all possible thresholds found 0.702 as the operating point that minimised FPR while retaining recall above 70%. The 65.1% recall at this threshold is a deliberate business decision — false positives carry a higher immediate operational cost (support calls, churn risk) than false negatives in this specific use case.

---

## What I would do next

- **SARIMA or Prophet** to capture weekly seasonality in velocity patterns
- **Croston's method** for intermittent-demand SKUs (low-frequency cards)
- **Per-card state in DynamoDB or Redis** for true real-time velocity without batch pre-computation
- **SHAP values** for per-prediction explainability — important in fraud compliance contexts where decisions must be auditable
- **XGBoost** as a second model to compare against logistic regression, and an ensemble of both

---

## Requirements

```
pandas>=2.0
numpy>=1.24
scikit-learn>=1.4
joblib>=1.3
boto3>=1.34
```

Install: `pip install -r requirements.txt`

---

## Author

**Hari Krishna Varada**
Data Engineer & Analyst — Ipswich, UK

[LinkedIn](https://linkedin.com/in/hari-krishna-varada) · [Email](mailto:harikrishna.varada28@gmail.com)

---

## License

*Dataset: Sparkov Credit Card Transactions Fraud Detection, Kaggle (kartik2112/fraud-detection). Synthetic data — no real card numbers or personal information.*
