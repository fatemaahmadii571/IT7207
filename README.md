
# IT7207 – Predictive Maintenance Using Machine Learning

## 1. Project Overview

This capstone project was developed for the Cloud ML Fundamentals course at Bahrain Polytechnic.

The project aims to identify machine failures using machine learning and AWS SageMaker. The prototype uses machine operating readings to classify whether a machine failure is detected, supporting maintenance decisions in industrial workshops.

## 2. Project Objectives

- Prepare and analyse the predictive maintenance dataset.
- Train and evaluate an XGBoost classification model.
- Compare model performance with a majority-class baseline.
- Deploy the selected model using AWS SageMaker.
- Validate machine readings and generate predictions.
- Evaluate model performance and resource usage.

## 3. Dataset

The project uses the AI4I 2020 Predictive Maintenance Dataset.

- Total records: 10,000
- Total columns: 14
- Target variable: Machine failure
- Problem type: Binary classification
- Dataset licence: CC BY 4.0
- DOI: 10.24432/C5HS5C

Dataset source:
https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset

For detailed feature descriptions, see the [Data Dictionary](DATA_DICTIONARY.md).

## 4. Model Input Features

| Feature | Unit or Value |
|---|---|
| Type | L, M or H |
| Air temperature | Kelvin |
| Process temperature | Kelvin |
| Rotational speed | RPM |
| Torque | Nm |
| Tool wear | Minutes |

### Target Variable

- 0: No machine failure
- 1: Machine failure

Identifiers and failure-mode columns are excluded from the model inputs to prevent target leakage.

## 5. Technologies Used

- Python
- JupyterLab
- AWS SageMaker
- Amazon S3
- XGBoost
- Pandas
- NumPy
- Scikit-learn
- Joblib

## 6. Project Workflow

1. Dataset loading and exploration
2. Data preparation and feature selection
3. Training, validation and test splitting
4. Baseline model evaluation
5. XGBoost model training
6. Model optimisation and selection
7. Model and preprocessor export
8. AWS SageMaker deployment
9. Batch inference and prediction
10. Performance evaluation and cleanup

## 7. Repository Structure

| File or Folder | Description |
|---|---|
| IT7207_Capstone.ipynb | Main project notebook |
| ai4i2020.csv | Original dataset |
| DATA_DICTIONARY.md | Dataset and feature documentation |
| example_inputs.json | Example machine readings |
| batch_input_processed.csv | Prepared batch inference inputs |
| batch_predictions.csv | Saved batch predictions |
| deployment/ | Inference script and dependencies |
| model_artifacts/ | Saved model and preprocessor |
| images/ | Supporting screenshots |
| .gitignore | File exclusion rules |

## 8. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/fatemaahmadii571/IT7207.git
cd IT7207
```

Install the required dependencies in the appropriate Python environment:

```bash
pip install -r deployment/requirements.txt
```

Python version: 3.10.20

Package versions: See deployment/requirements.txt and the notebook environment information.

Open IT7207_Capstone.ipynb in JupyterLab.

Use an approved AWS Academy environment and configure the permitted AWS region, execution role and S3 bucket before running cloud-related cells.

## 9. Model Training

The project uses XGBoost for binary classification.

The selected model and fitted preprocessing transformer are saved separately:

- model_artifacts/final_xgboost_model.pkl
- model_artifacts/preprocessor.pkl

The saved artifacts allow inference without retraining the model.

Training settings, baseline comparison and model selection are documented in the main notebook.

## 10. Deployment and Inference

### Local Inference

The local inference script is available in:

[deployment/inference.py](deployment/inference.py)

The script loads the saved model and preprocessor, validates incoming JSON readings, applies preprocessing and returns machine failure predictions.

### AWS Cloud Deployment

AWS SageMaker Batch Transform is used for cloud batch inference through the native XGBoost container.

The preprocessed batch input is uploaded to Amazon S3, processed by the deployed model and the prediction results are saved to Amazon S3.

The batch transform job completed successfully, and all 1,500 cloud predictions matched the local model predictions.

The batch workflow and deployment configuration are documented in the project notebook.

## 11. Example Input

```json
{
  "Type": "M",
  "Air temperature [K]": 298.1,
  "Process temperature [K]": 308.6,
  "Rotational speed [rpm]": 1551,
  "Torque [Nm]": 42.8,
  "Tool wear [min]": 0
}
```

Additional examples are available in [example_inputs.json](example_inputs.json).

## 12. Prediction Output

The inference script returns a predicted class and its corresponding description:

- 0: No Machine Failure Detected
- 1: Machine Failure Detected

## 13. Input Validation and Testing

| Test Case | Result |
|---|---|
| Missing required fields | Passed |
| Unsupported machine types | Passed |
| Non-numeric input values | Passed |
| Non-finite numerical values | Passed |
| Six valid input cases from both classes | Passed |
| Saved model reload and prediction | Passed |
| Local and cloud prediction consistency | Passed |
| AWS Batch Transform completion | Passed |

All 1,500 cloud predictions matched the local model predictions.

## 14. Model Evaluation

### Final Test Results

| Evaluation Metric | Result |
|---|---|
| Accuracy | 97.53% |
| Precision | 60.94% |
| Recall | 76.47% |
| F1-score | 67.83% |

Precision, recall and F1-score refer to machine failure class 1.

### Validation Model Comparison

| Model | Validation Accuracy |
|---|---|
| Majority-class baseline | 96.60% |
| Original XGBoost | 97.27% |
| Optimised XGBoost | 95.47% |

The original XGBoost model was selected as the final model.

The evaluation considers class imbalance, false positives and false negatives. Although the model achieves high accuracy, some machine failures may remain undetected.

## 15. Resource Usage

| Resource | Details |
|---|---|
| Training duration | Not recorded |
| Batch inference duration | 115.59 seconds |
| Notebook instance type | ml.m4.xlarge |
| Batch Transform instance type | ml.m5.large |
| AWS region | us-east-1 |
| Number of batch records | 1,500 |
| Model size | 630.23 KB |
| Total artifact size | 632.71 KB |
| Local and cloud prediction agreement | 100% |

Batch inference avoids the need to maintain a continuously running real-time endpoint.

## 16. Limitations

The dataset contains synthetic machine readings and may not fully represent real industrial equipment.

The model identifies machine failure from the supplied readings rather than predicting exactly when a future failure will occur.

The prototype should be validated using real industrial data before production use.

## 17. Security and Cleanup

AWS credentials, access keys and session tokens must not be included in the public repository.

AWS resources created for the project should be cleaned up after testing, where permitted.

The saved model, preprocessing transformer, notebook and prediction files are retained for reproducibility.

## 18. References

- UCI Machine Learning Repository
- AWS SageMaker Documentation
- XGBoost Documentation
- Scikit-learn Documentation
- IT7207 Cloud ML Fundamentals course materials

## 19. Author

Fatema Ahmadi

Bachelor of ICT

Cloud Computing and Information Systems

Bahrain Polytechnic

Academic Year: 2026–2027


## 20. Local Testing and Validation

The deployment code and saved model artifacts were tested locally using Python 3.11.7 to verify input validation, model loading, preprocessing, and prediction functionality.

### Unit Testing

Five automated unit tests were implemented in `deployment/test_inference.py` using the Python unittest framework.

To reproduce the tests:

```bash
cd deployment
py -3.11 -m pip install -r requirements.txt
py -3.11 -m unittest test_inference.py -v
```

| Test Case | Result |
|---|---|
| Valid input | Passed |
| Missing required field | Passed |
| Unsupported machine type | Passed |
| Non-numeric value | Passed |
| Non-finite value | Passed |

All five unit tests passed successfully with no errors or failures.

![Unit Testing Results](images/unit_test_results.png)

### Model and Preprocessor Loading

The saved XGBoost model and preprocessing pipeline were successfully loaded using Joblib.

- Model: XGBClassifier
- Preprocessor: ColumnTransformer
- Model file verification: Successful
- Preprocessor file verification: Successful

![Model and Preprocessor Loading](images/model_loading_test.png)

### Local Prediction Testing

The saved model and preprocessing pipeline were tested using machine operating data to verify that both prediction classes could be produced.

#### Class 0 - No Machine Failure

The model successfully returned prediction class 0, indicating no predicted machine failure for the selected input.

![Class 0 Prediction](images/local_prediction_class0.png)

#### Class 1 - Machine Failure

A machine failure record from the original dataset was selected for testing. The model returned prediction class 1, matching the actual class.

![Class 1 Prediction](images/local_prediction_class1.png)

### Testing Summary

All five input validation tests passed, both saved artifacts were loaded successfully, and the model generated predictions for both classes. These results demonstrate local functionality and reproducibility for the tested cases.
