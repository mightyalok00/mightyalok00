# Alok Agarwal | AI/ML & Data Science

Jodhpur, India · Junior Data Scientist and Machine Learning Engineer roles · Available January 2027

[PDF résumé](https://github.com/mightyalok00/alok--ai--portfolio/blob/main/app/static/resume.pdf?v=recruiter8) · [Word résumé](https://github.com/mightyalok00/alok--ai--portfolio/raw/refs/heads/main/app/static/resume.docx?v=recruiter8) · [LinkedIn](https://www.linkedin.com/in/alok-agarwal-seo-ai-ml/) · [Email](mailto:classyalok00@gmail.com)

## Retail demand forecasting

**Can sales history beat a simple forecast?**

I analysed 541,909 invoice lines from UCI Online Retail and compared an LSTM with a forecast that repeats the preceding week. On 30,171 held-out product weeks, mean absolute error fell from 29.44 to 26.02 units. That is an 11.62% reduction.

![Retail demand forecast dashboard](https://raw.githubusercontent.com/mightyalok00/alok--ai--portfolio/main/app/static/images/result1.png)

On the same one-week holdout, the previous-week baseline scored 29.44 units, Random Forest scored 28.95 and the LSTM scored 26.02. The hosted dashboard uses historical transactions. The Docker configuration can run Streamlit and FastAPI together.

**Limitations and next steps**

An average can hide errors on low-volume products. Before using the forecast for purchasing, I would compare performance by sales volume and measure the cost of stockouts.

[Source code and setup](https://github.com/mightyalok00/ecommerce-intelligence) · [Deployment guide](https://github.com/mightyalok00/ecommerce-intelligence/blob/HEAD/deploy/README.md) · [Portfolio page](https://alok-ai-portfolio.onrender.com/static/cases/retail.html) · [One-minute walkthrough](https://github.com/mightyalok00/alok--ai--portfolio/blob/main/app/static/cases/retail.mp4)

## VisionLab

**Which mistakes does overall accuracy hide?**

I evaluated a TensorFlow/Keras CNN on 10,000 Fashion-MNIST test images and inspected the confusion matrix. Accuracy reached 91.52%, but shirt recall was 76.7%. I packaged batch prediction in a Dockerised FastAPI service with automated tests.

![Fashion-MNIST test confusion matrix](https://raw.githubusercontent.com/mightyalok00/alok--ai--portfolio/main/app/static/images/result2.png)

I measured TensorFlow inference on a CPU after 20 warm-up iterations. Across 200 single-image runs, the median was 53.08 ms and the 95th percentile was 91.66 ms. The separate end-to-end API benchmark measured 100 requests. Median latency was 67.84 ms and the 95th percentile was 101.97 ms. Expected calibration error was 0.0196 across ten confidence bins.

**Limitations and next steps**

Fashion-MNIST contains small grayscale images. I would evaluate real catalogue photos separately before using this model for product tagging.

[Source code and setup](https://github.com/mightyalok00/visionlab-cnn-fastapi) · [CPU benchmark](https://github.com/mightyalok00/visionlab-cnn-fastapi/blob/HEAD/reports/benchmark_summary.json) · [Portfolio page](https://alok-ai-portfolio.onrender.com/static/cases/visionlab.html) · [One-minute walkthrough](https://github.com/mightyalok00/alok--ai--portfolio/blob/main/app/static/cases/visionlab.mp4)

## MiniGPT Nexus

**How can a document assistant run locally with 6 GB of GPU memory?**

I integrated pretrained Qwen3 4B with document retrieval, OCR and calculator tools. SQLite stores conversation history. The trainable decoder-only Transformer is a separate experiment.

![MiniGPT Nexus chat interface](https://raw.githubusercontent.com/mightyalok00/alok--ai--portfolio/main/app/static/images/result4.png)

The assistant uses SQLite full-text search for indexed documents and passes up to three excerpts to Qwen. It can read a screenshot with OCR and route arithmetic to Python. A synthetic check of the retrieval function found the expected passage first for eight direct questions and missed four paraphrases (Hit@1 and Hit@3 both 8/12). Three of four questions with no answer in the document still returned unrelated passages. This measures passage selection only, not model answer quality.

**Limitations and next steps**

Running locally demonstrates feasibility. The small test uses eight fictional facts with controlled spacing. I would next compare retrieval methods on real documents and score citation accuracy separately.

[Reproducible test](retrieval_check.py) on [MiniGPT revision 642d40d](https://github.com/mightyalok00/MiniGPT-Nexus/blob/642d40d5433293d1cc40177944a0d9f1e7bd42d3/nexus/assistant/library.py). Run `python retrieval_check.py /path/to/MiniGPT-Nexus` with SQLite FTS5. The fixture uses eight isolated fictional facts, eight direct questions, four paraphrases and four unanswered questions.

[Source code and setup](https://github.com/mightyalok00/MiniGPT-Nexus) · [Watch the 16-second demo](https://github.com/mightyalok00/MiniGPT-Nexus/blob/main/assets/demo.mp4) · [Portfolio page](https://alok-ai-portfolio.onrender.com/static/cases/minigpt.html) · [One-minute walkthrough](https://github.com/mightyalok00/alok--ai--portfolio/blob/main/app/static/cases/minigpt.mp4)

## Bank customer churn

**How well can a model rank customers by churn risk?**

I compared four classifiers on 165,031 cleaned records. The Gini decision tree achieved 0.8695 ROC-AUC and 0.6218 F1. ROC-AUC measures ranking across thresholds. F1 reflects precision and recall at the chosen threshold.

![Bank churn ROC curve](https://raw.githubusercontent.com/mightyalok00/alok--ai--portfolio/main/app/static/images/result3.png)

The Gini tree and tuned Random Forest tied on ROC-AUC to four decimal places. At the evaluated thresholds, the tree achieved 0.6218 F1 versus 0.6175 for the forest. Performance depends on the threshold and the cost of contacting customers.

**Limitations and next steps**

A retention team has a limited contact budget. I would compare precision at the top of the ranked list before selecting a contact threshold.

[Source code and setup](https://github.com/mightyalok00/bank-customer-churn-prediction) · [Model comparison](https://github.com/mightyalok00/bank-customer-churn-prediction#readme) · [Portfolio page](https://alok-ai-portfolio.onrender.com/static/cases/churn.html)

## Sentinel AIOps

**How quickly can an engineer narrow down the source of a fault?**

I evaluated an LSTM-based root cause ranking workflow against known injection targets. The benchmark measures how often the affected component appears on the initial shortlist.

Across 30 injected faults, Sentinel ranked the target first in 66.7% of cases and in the first three in 80%. Mean reciprocal rank was 0.722. These scores measure whether the true target appeared near the top of a ranked list.

**Limitations and next steps**

Thirty controlled cases cannot establish performance across live incidents. I would test new fault types and compare alert volumes over time.

[Source code and setup](https://github.com/mightyalok00/sentinel-aiops) · [Benchmark data](https://github.com/mightyalok00/sentinel-aiops/blob/HEAD/artifacts/rca_benchmark_results.json) · [Portfolio page](https://alok-ai-portfolio.onrender.com/static/cases/sentinel.html)

