# Traffic Accident Analysis

> An end-to-end Data Science project focused on analyzing road traffic accident patterns, identifying contributing factors, and predicting accident severity using Machine Learning.

## Project Overview

Traffic accidents are a major public safety concern. Understanding when, where, and under what conditions accidents occur can provide valuable insights into traffic safety patterns.

This project explores the **US Accidents (2016–2023)** dataset to identify patterns and relationships between accident severity, geographical locations, weather conditions, road infrastructure, and temporal factors.

The project combines data profiling, data cleaning, exploratory data analysis (EDA), data visualization, feature engineering, and Machine Learning classification to analyze accident characteristics and predict accident severity.

## Project Objectives

- Analyze traffic accident patterns across different locations and time periods.
- Identify weather and road infrastructure conditions associated with traffic accidents.
- Explore the distribution and characteristics of accident severity.
- Discover meaningful insights through exploratory data analysis and visualization.
- Develop Machine Learning models to predict accident severity.
- Evaluate model performance using appropriate classification metrics.

## Dataset
**Dataset:** US Accidents (2016–2023)

**Source:** [Kaggle – US Accidents Dataset](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents)

The dataset contains historical traffic accident records across the United States, including geographical, temporal, weather, and road-related information.

Some of the important features include:

| Feature | Description |
|---|---|
| `Start_Time` | Accident start time |
| `End_Time` | Accident end time |
| `Start_Lat` | Starting latitude |
| `Start_Lng` | Starting longitude |
| `Temperature(F)` | Temperature during the accident |
| `Weather_Condition` | Weather conditions |
| `Visibility(mi)` | Visibility distance |
| `Wind_Speed(mph)` | Wind speed |
| `Traffic_Signal` | Traffic signal presence |
| `Crossing` | Crossing presence |
| `Junction` | Junction presence |
| `Severity` | Accident severity classification (target variable) |

**Note:** The original dataset is large and is not included in this repository. A local copy is required to reproduce the complete workflow.

## 🛠️ Tools & Technologies

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Statistical Analysis | SciPy |
| Machine Learning | Scikit-learn |
| Data Visualization | Matplotlib, Seaborn |
| Development Environment | Jupyter Notebook |
| Version Control | Git, GitHub |

## Project Workflow

The project follows a structured data science workflow:

1. **Data Profiling**
   - Understand dataset structure and characteristics.
   - Inspect data types, missing values, and duplicate records.
   - Identify potential data quality issues.

2. **Data Cleaning**
   - Handle missing values and duplicate records.
   - Validate numerical values and physical ranges.
   - Prepare the dataset for further analysis.

3. **Exploratory Data Analysis (EDA)**
   - Analyze accident distribution and severity.
   - Explore temporal patterns by hour, day, and month.
   - Investigate geographical accident distributions.
   - Examine relationships between weather and road conditions.

4. **Feature Engineering**
   - Extract temporal features from accident timestamps.
   - Create additional features related to rush hours and weekends.
   - Prepare numerical, categorical, and binary features for modeling.

5. **Machine Learning**
   - Develop classification models to predict accident severity.
   - Apply preprocessing pipelines.
   - Compare model performance using validation and testing data.

6. **Model Evaluation**
   - Evaluate classification performance.
   - Analyze confusion matrices and classification reports.
   - Compare accuracy, precision, recall, and F1-score.

## Exploratory Data Analysis

The analysis focuses on several important dimensions:

- **Accident Severity:** Distribution and comparison of accident severity levels.
- **Temporal Analysis:** Accident patterns across hours, weekdays, and months.
- **Geographical Analysis:** Accident distribution across states and locations.
- **Weather Analysis:** Relationships between weather conditions and accident severity.
- **Road Infrastructure:** Examination of traffic signals, crossings, junctions, and other road features.

## Machine Learning

This project uses supervised Machine Learning classification to predict the `Severity` variable.

The modeling process includes:

- Feature selection and preprocessing.
- Numerical and categorical feature transformation.
- Training and testing data separation.
- Cross-validation.
- Model comparison and evaluation.

**Model Configuration:**
- Target variable: `Severity`
- Test size: 20%
- Cross-validation: 3 folds
- Temporal split reference year: 2022
- Random state: 42
- Sampling configuration: 500,000 records

To reduce potential data leakage, features that may only become available after an accident are excluded from the modeling features.

## Model Evaluation

Model performance is evaluated using:

| Metric | Purpose |
|---|---|
| Accuracy | Overall classification correctness |
| Precision | Reliability of positive predictions |
| Recall | Ability to identify actual class instances |
| F1-Score | Balance between precision and recall |
| Confusion Matrix | Comparison of actual and predicted classes |

The evaluation also considers performance across individual severity classes rather than relying solely on overall accuracy.

## Project Structure

```text
Traffic-Accident-Analysis/
│
├── docs/
│   └── Project documentation
│
├── notebooks/
│   └── Jupyter notebooks for analysis
│
├── reports/
│   └── Generated analysis reports and figures
│
├── src/
│   └── Python source code
│
├── tests/
│   └── Project testing files
│
├── config.py
├── prd.md
├── requirements.txt
└── .gitignore
```

## Installation & Usage

### 1. Clone the Repository

```bash
git clone https://github.com/andakaaryaputra/Traffic-Accident-Analysis.git

cd Traffic-Accident-Analysis
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the Dataset

Download the US Accidents dataset from Kaggle.

Place the original dataset in the project root directory:

```text
Traffic-Accident-Analysis/
│
├── US_Accidents_March23.csv
└── data/
```

The project configuration also defines paths for the sampled and cleaned datasets inside the `data/` directory.

### 5. Run the Analysis

Open the `notebooks/` directory and execute the notebooks according to their analysis stages.

Use Jupyter Notebook:

```bash
jupyter notebook
```

Run the analysis sequentially to reproduce the data processing, exploration, visualization, and modeling workflow.

## Limitations

- The analysis depends on the completeness and quality of the original dataset.
- The dataset represents recorded accidents and does not necessarily capture every traffic accident.
- The Machine Learning predictions depend on the available features and historical data.
- Model predictions should be interpreted as analytical estimates, not definitive conclusions about accident causation.
