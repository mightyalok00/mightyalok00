# Alok Agarwal | AI/ML & Data Science

I build forecasting, computer vision and generative AI applications with Python, SQL and PyTorch. My background is in digital marketing and SEO.

**Jodhpur, India · Junior Data Scientist / Machine Learning Engineer · Available January 2027**

## Recruiter quick links

<a href="https://alok-ai-portfolio.onrender.com/"><img src="https://img.shields.io/badge/Portfolio-live-0f766e?style=for-the-badge" alt="Open portfolio"></a>
<a href="https://github.com/mightyalok00/alok--ai--portfolio/blob/main/app/static/resume.pdf?v=recruiter8"><img src="https://img.shields.io/badge/PDF%20resume-download-b91c1c?style=for-the-badge" alt="Download PDF resume"></a>
<a href="https://github.com/mightyalok00/alok--ai--portfolio/raw/refs/heads/main/app/static/resume.docx?v=recruiter8"><img src="https://img.shields.io/badge/Word%20resume-download-1d4ed8?style=for-the-badge" alt="Download Word resume"></a>
<a href="mailto:classyalok00@gmail.com"><img src="https://img.shields.io/badge/Email-classyalok00%40gmail.com-ea580c?style=for-the-badge" alt="Email Alok Agarwal"></a>
<a href="https://www.linkedin.com/in/alok-agarwal-seo-ai-ml/"><img src="https://img.shields.io/badge/LinkedIn-profile-0a66c2?style=for-the-badge" alt="Open LinkedIn profile"></a>

[Five project case studies](docs/case-studies.md) · [Email me](mailto:classyalok00@gmail.com)

### Five live project buttons

<a href="https://mightyalok00.github.io/alok--ai--portfolio/retail.html"><img src="https://img.shields.io/badge/Live%20demo-Retail%20forecasting-16a34a?style=for-the-badge" alt="Open retail forecasting demo"></a>
<a href="https://mightyalok00.github.io/alok--ai--portfolio/churn.html"><img src="https://img.shields.io/badge/Live%20demo-Bank%20churn-16a34a?style=for-the-badge" alt="Open bank churn demo"></a>
<a href="https://alok-ai-portfolio.onrender.com/static/cases/visionlab.html#explore"><img src="https://img.shields.io/badge/Explore-VisionLab%20CNN-7c3aed?style=for-the-badge" alt="Explore VisionLab CNN project"></a>
<a href="https://alok-ai-portfolio.onrender.com/static/cases/minigpt.html#explore"><img src="https://img.shields.io/badge/Explore-MiniGPT%20RAG-7c3aed?style=for-the-badge" alt="Explore MiniGPT RAG project"></a>
<a href="https://alok-ai-portfolio.onrender.com/static/cases/sentinel.html#explore"><img src="https://img.shields.io/badge/Explore-Sentinel%20AIOps-7c3aed?style=for-the-badge" alt="Explore Sentinel AIOps project"></a>

## Interactive demos

Run either demo in your browser without a login. The full Streamlit dashboards may take a moment to wake up.

- [**Retail forecasting demo**](https://mightyalok00.github.io/alok--ai--portfolio/retail.html) · [Full Streamlit dashboard](https://eecommerce-intelligence.streamlit.app/) — Compare three forecasting methods across 30,171 held-out product weeks.
- [**Bank churn demo**](https://mightyalok00.github.io/alok--ai--portfolio/churn.html) · [Full Streamlit dashboard](https://alok-bank-churn-predictor.streamlit.app/) — Change a fictional customer profile and score it with the trained decision tree.

## Where to start

| Role | Work sample | What I tested |
| --- | --- | --- |
| Data science | [Retail forecasts](https://github.com/mightyalok00/ecommerce-intelligence) | Did an LSTM beat repeating last week’s sales? |
| ML engineering | [VisionLab API](https://github.com/mightyalok00/visionlab-cnn-fastapi/blob/HEAD/reports/benchmark_summary.json) | Across 100 requests, median latency was 67.84 ms and p95 was 101.97 ms. |
| Generative AI | [Retrieval test](docs/retrieval_check.py) | SQLite found the right passage in the top three for all eight direct queries but missed all four paraphrases in a synthetic test. |

### Explore the test results

[Compare forecast errors](https://alok-ai-portfolio.onrender.com/static/cases/retail.html#explore) · [Compare CPU batch sizes](https://alok-ai-portfolio.onrender.com/static/cases/visionlab.html#explore) · [Replay 16 retrieval queries](https://alok-ai-portfolio.onrender.com/static/cases/minigpt.html#explore) · [Inspect fault rankings](https://alok-ai-portfolio.onrender.com/static/cases/sentinel.html#explore)

## Selected projects

### [Retail demand forecasting](https://github.com/mightyalok00/ecommerce-intelligence)

On 30,171 held-out product weeks, my LSTM reduced one-week forecast MAE by 11.62% versus repeating the previous week’s sales (29.44 to 26.02).

**Python · SQL · LSTM · Streamlit**

### [VisionLab](https://github.com/mightyalok00/visionlab-cnn-fastapi)

My CNN classified 91.52% of 10,000 Fashion-MNIST test images correctly. Shirt recall was only 76.7%, showing where the model still struggles.

**TensorFlow · Keras · CNN · FastAPI · Docker**

### [MiniGPT Nexus](https://github.com/mightyalok00/MiniGPT-Nexus)

I integrated pretrained Qwen3 4B into a local retrieval-augmented generation (RAG) application for a 6 GB GPU.

**Generative AI · RAG · PyTorch · SQLite**

### [Bank customer churn](https://github.com/mightyalok00/bank-customer-churn-prediction)

I compared four classifiers on 165,031 cleaned records. The Gini decision tree achieved 0.8695 ROC-AUC and 0.6218 F1.

**Python · scikit-learn · Classification**

### [Sentinel AIOps](https://github.com/mightyalok00/sentinel-aiops)

The affected target ranked in the top three for 24 of 30 injected faults. Splitting the benchmark by fault type revealed that the model missed all five delay cases. I would investigate latency signals before using these rankings for incident triage.

### [Hospital operations in SQL](https://github.com/mightyalok00/apollo-patient-flow-SQL-analysis)

I used CTEs, joins and window functions to examine admissions, wait times and readmissions. No department exceeded 90% occupancy in the dataset, so the analysis did not support an across-the-board capacity warning.

## From search analytics to machine learning

I ran my own business from 2018 to 2025. At The Local Strategist, I track how search visibility translates into customer actions. Over three months, organic clicks rose from 299 to 809. That experience shapes how I evaluate models. For example, in my retail project I checked whether a neural network could beat a simple forecast before considering it for demand planning.

[Sales dashboard](https://github.com/mightyalok00/mega-market-sales-dashboard) · [FastAPI portfolio source](https://github.com/mightyalok00/alok--ai--portfolio) · [SQL patient flow analysis](https://github.com/mightyalok00/apollo-patient-flow-SQL-analysis) · [Movie recommendations](https://github.com/mightyalok00/movie-recommendation-system-scikit-learn)

## Technical evidence

- [VisionLab inference benchmark](https://github.com/mightyalok00/visionlab-cnn-fastapi/blob/HEAD/reports/benchmark_summary.json) · Median single-image CPU inference took 53.08 ms over 200 runs.
- [MiniGPT demonstration](https://github.com/mightyalok00/MiniGPT-Nexus/blob/main/assets/demo.mp4) · Watch the 16-second walkthrough.
- [Sentinel AIOps benchmark](https://github.com/mightyalok00/sentinel-aiops/blob/HEAD/artifacts/rca_benchmark_results.json) · The injected fault target ranked in the first three in 80% of 30 test cases.

- [VisionLab calibration report](https://github.com/mightyalok00/visionlab-cnn-fastapi/blob/HEAD/reports/model_reliability.md) · On 10,000 test images, the expected calibration error was 0.0196 across ten confidence bins. The largest gap in a single bin reached 0.2615.
- [Retail forecast release checks](https://github.com/mightyalok00/ecommerce-intelligence/actions/runs/52741663911) - I replayed 30,171 historical product-week forecasts in GitHub Actions. The LSTM beat the previous-week baseline in all eight weeks (26.02 vs 29.44 units MAE). I added MLflow promotion gates, tested alias rollback and FastAPI inference, and configured weekly checks for drift and forecast errors.
- [Retail deployment guide](https://github.com/mightyalok00/ecommerce-intelligence/blob/HEAD/deploy/README.md) · The hosted dashboard uses a historical snapshot. The Docker configuration supports Streamlit and FastAPI together.
- [MiniGPT architecture](https://github.com/mightyalok00/MiniGPT-Nexus/blob/HEAD/docs/portfolio.md) · See how the assistant routes calculations, runs pretrained Qwen3 and separates the trainable decoder experiment.

## Latest repositories

<!-- LATEST-REPOS:START -->
- [**visionlab-cnn-fastapi**](https://github.com/mightyalok00/visionlab-cnn-fastapi) — End-to-end Fashion-MNIST classification using scratch CNNs, leak-free validation Macro-F1 model selection, and a production FastAPI service with an interactive web playground. (⭐ 1)
- [**alok--ai--portfolio**](https://github.com/mightyalok00/alok--ai--portfolio) — A modern, animated personal portfolio built with FastAPI, showcasing SEO, digital marketing, data analytics, Python, and AI/ML projects, with interactive project exploration, a resume, and client contact features.
- [**ecommerce-intelligence**](https://github.com/mightyalok00/ecommerce-intelligence) — Retail data science and machine learning platform: Python, SQL analytics (MySQL reporting), Streamlit, FastAPI, Random Forest and LSTM demand forecasting, RFM segmentation, co-purchase recommendations and RetailGPT evidence retrieval. (⭐ 1)
- [**MiniGPT-Nexus**](https://github.com/mightyalok00/MiniGPT-Nexus) — Local assistant using pretrained Qwen3 4B, document retrieval, OCR and SQLite, with a separate trainable decoder-only Transformer. (⭐ 1)
- [**celeba-face-intelligence-suite**](https://github.com/mightyalok00/celeba-face-intelligence-suite) — End-to-end facial attribute classification and identity verification system powered by deep learning (ViT, ResNet, XGBoost), MySQL 8.0 knowledge graph, and Model Context Protocol (MCP).
- [**autovideo-ai**](https://github.com/mightyalok00/autovideo-ai) — 🎬 100% Free, Autonomous AI Long-Form Video Producer: Local Ollama scripts, Neural TTS voiceovers, FFmpeg Ken Burns rendering, and YouTube SEO packaging.
<!-- LATEST-REPOS:END -->
