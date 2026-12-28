# Alok Agarwal | Applied machine learning

[Résumé](https://github.com/mightyalok00/alok--ai--portfolio/blob/main/app/static/resume.pdf) · [Portfolio](https://alok-ai-portfolio.onrender.com/) · [Contact](mailto:classyalok00@gmail.com)

## Retail demand forecasting

**Can sales history beat a simple forecast?**

I analysed 541,909 invoice lines from UCI Online Retail and compared an LSTM with a forecast that repeats the preceding week. On 30,171 held-out product weeks, mean absolute error fell from 29.44 to 26.02 units. That is an 11.62% reduction.

![Retail demand forecast dashboard](https://raw.githubusercontent.com/mightyalok00/alok--ai--portfolio/main/app/static/images/result1.png)

**Limitations and next steps**

An average can hide errors on low-volume products. Before using the forecast for purchasing, I would compare performance by sales volume and measure the cost of stockouts.

[Source code and setup](https://github.com/mightyalok00/ecommerce-intelligence)

## VisionLab

**Which mistakes does overall accuracy hide?**

I evaluated a CNN on 10,000 Fashion-MNIST test images and inspected the confusion matrix. Accuracy reached 91.52%, but shirt recall was 76.7%. I packaged batch prediction in a Dockerised FastAPI service with automated tests.

![Fashion-MNIST test confusion matrix](https://raw.githubusercontent.com/mightyalok00/alok--ai--portfolio/main/app/static/images/result2.png)

**Limitations and next steps**

Fashion-MNIST contains small grayscale images. I would evaluate real catalogue photos separately before using this model for product tagging.

[Source code and setup](https://github.com/mightyalok00/visionlab-cnn-fastapi)

## MiniGPT Nexus

**How can a document assistant run locally with 6 GB of GPU memory?**

I integrated pretrained Qwen3 4B with document retrieval, OCR and calculator tools. SQLite stores conversation history. The trainable decoder-only Transformer is a separate experiment.

![MiniGPT Nexus chat interface](https://raw.githubusercontent.com/mightyalok00/alok--ai--portfolio/main/app/static/images/result4.png)

**Limitations and next steps**

Running locally demonstrates feasibility. To measure answer quality, I would score retrieval and citation accuracy against a fixed question set, including questions the documents cannot answer.

[Source code and setup](https://github.com/mightyalok00/MiniGPT-Nexus)

## Bank customer churn

**How well can a model rank customers by churn risk?**

I compared four classifiers on 165,031 cleaned records. The Gini decision tree achieved 0.8695 ROC-AUC and 0.6218 F1. ROC-AUC measures ranking across thresholds. F1 reflects precision and recall at the chosen threshold.

![Bank churn ROC curve](https://raw.githubusercontent.com/mightyalok00/alok--ai--portfolio/main/app/static/images/result3.png)

**Limitations and next steps**

A retention team has a limited contact budget. I would compare precision at the top of the ranked list before selecting a contact threshold.

[Source code and setup](https://github.com/mightyalok00/bank-customer-churn-prediction)

