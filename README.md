# AI-fellowship-exam
Solution to the Exam 3

To: Project Stakeholders
From: Dasaolu Samuel
Date: November 7, 2025
Subject: Final Report: White Wine Quality Prediction Model

1. Executive Summary

This report details the successful development of a machine learning model to predict white wine quality. The model transforms the subjective 1-10 quality rating into four actionable business categories: bad, Average, Good, and best.

Based on my analysis, the Base Random Forest Classifier provided the highest performance, achieving a weighted F1-Score of 0.6735 and an accuracy of 0.6986. This model was chosen over a tuned RandomizedSearchCV model, as the optimized version's F1-Score was lower (0.6542).

Crucially, the model identifies alcohol content, density, and volatile acidity as the most significant chemical drivers of quality. This report outlines how these findings can be immediately leveraged to improve quality control, optimize production, and reduce waste.

2. Project Process & Data Methodology

My approach was systematic to ensure the final model is reliable and built on clean data.

Data Cleaning: The initial dataset contained 4,898 records. I identified and removed 937 duplicate entries, resulting in a clean dataset of 3,961 unique wines. No missing values were found.

Feature Engineering: To create a model with clear business outcomes, I re-mapped the numeric 1-10 quality score into four distinct grades: best (8, 9), Good (6, 7), Average (5), and bad (3, 4).

Preprocessing: I used StandardScaler to normalize all 11 chemical features, ensuring that variables with large ranges (like total sulfur dioxide) did not disproportionately influence the model. The data was split into training (3,168 rows) and testing (793 rows) sets using an 80/20 division with stratify=y to ensure the class imbalance was preserved in both sets.

Model Selection: I rigorously tested three distinct classifiers. The Random Forest (F1: 0.6735) clearly outperformed both Logistic Regression (F1: 0.6455) and Support Vector (SVC) (F1: 0.6484). Therefore, the Base Random Forest was selected as the champion model.

3. Model Performance & Interpretation

The final model's metrics provide a clear picture of its predictive capabilities.

Key Metrics (Base Random Forest):

Weighted F1-Score: 0.6735 (This is our "primary" metric, as it balances Precision and Recall for an imbalanced dataset).

Accuracy: 0.6986

Precision (Weighted): 0.6889

Recall (Weighted): 0.6986

Interpretation of the Confusion Matrix (Code Cell 24 in Notebook):

High Confidence on Core Products: The model is very effective at identifying Average and Good wines, which constitute the bulk of our inventory (e.g., it correctly identified 371 Good wines). You can trust its predictions for sorting these main categories.

"Flagging System" for Extremes: The model struggles to identify the rare best (only 5 correct) and bad (only 8 correct) categories. This is a direct result of the extreme class imbalance (very few samples to learn from).

Business Implication: The model should be used as a high-confidence sorter for Average and Good wines. Any prediction of best or bad should be treated as a priority flag for mandatory review by an expert human taster. This optimizes the experts' time.

4. Key Drivers of Wine Quality

My analysis of the correlation matrix (Cell 24 in Notebook) identified the most critical chemical factors influencing the original quality score. This gives us specific, actionable targets for production.

Alcohol (Correlation: 0.46): This is the single strongest positive driver. Higher alcohol content is the most consistent indicator of a high-quality score.

Density (Correlation: -0.34): The strongest negative driver. Lower density (which often correlates with higher alcohol and less residual sugar) is a key sign of higher quality.

Volatile Acidity (Correlation: -0.19): A primary negative factor. Lowering this "vinegar" or "sharp" taste is crucial for improving perceived quality.

Factors like fixed acidity and residual sugar had a much weaker correlation, suggesting they are less critical as quality differentiators.

5. Business Applications & Recommendations

This model provides two immediate pathways to enhance profitability:

Data-Driven Production R&D:

Action: Focus process improvements on the Top 3 Drivers. Experiment with fermentation processes that can consistently increase final alcohol content while lowering volatile acidity and density.

Impact: Systematically increase the quality and value of your inventory by targeting the chemical profiles the model identifies as Good or best.

Real-Time Quality Control & Sorting:

Action: Deploy this model via the API. When a sample from a new vat is tested, the 11 chemical values can be sent for an instant prediction.

Impact: This allows for immediate sorting before bottling, ensuring consistency for each product line. It also prevents "bad" batches from being bottled, saving resources and preventing brand damage. This turns quality control from a reactive process into a predictive, cost-saving one.