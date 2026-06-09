# 🌾 Intelligent Crop Recommendation System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Scikit--Learn](https://img.shields.io/badge/Scikit--Learn-Latest-orange.svg)](https://scikit-learn.org/)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge.svg)](https://crop-recommendation-system-kgtwuaxtbh8skmz3l35vre.streamlit.app/)

An end-to-end Predictive Analytics application designed to maximize agricultural yield efficiency. By evaluating critical soil chemical properties and real-time environmental metrics, this system leverages Machine Learning to recommend the most viable crop type for cultivation.

> 🚀 **Live Application:** [Access the Live Crop Recommendation Dashboard Here](https://crop-recommendation-system-kgtwuaxtbh8skmz3l35vre.streamlit.app/)

---

## 🚀 About the Project

Traditional agricultural forecasting often relies on static historical heuristics, leading to suboptimal soil usage and lower yields. This system addresses that problem by introducing an algorithmic approach to precision farming. 

The application implements a predictive classification workflow:

1. **Analytical Data Pipeline (`train_model.py`):** Trains a multi-class predictive classification model using **Scikit-Learn** on a rich dataset mapping soil nutrients and atmospheric metrics. The trained logic is serialized into a highly optimized binary format (`crop_model.pkl`) for minimal serving latency.
2. **Interactive Presentation Layer (`app.py`):** A responsive, user-friendly interface built with **Streamlit** and deployed globally on **Streamlit Community Cloud**. It validates incoming user input and feeds numerical data points into the model pipeline for real-time predictions.

### 📊 Predictive Features Evaluated
The predictive model profiles the soil chemistry and regional climate across **7 distinct parameters** before rendering an optimal crop match:
* **Nitrogen (N):** Ratio of nitrogen content in the soil.
* **Phosphorus (P):** Ratio of phosphorous content in the soil.
* **Potassium (K):** Ratio of potassium content in the soil.
* **Temperature:** Ambient temperature in Celsius.
* **Humidity:** Relative air humidity percentage.
* **pH Level:** The exact acidity or alkalinity value of the soil.
* **Rainfall:** Average regional precipitation measured in mm.

---

## 🛠️ Tech Stack & Dependencies

* **Core ML & Analytics:** Scikit-Learn, Pandas, NumPy
* **Frontend Web UI:** Streamlit
* **Model Serialization:** Joblib / Pickle
* **Cloud Infrastructure:** GitHub Actions VCS, Streamlit Cloud Pipelines

---

## 📂 Project Repository Structure

```text
Crop-Recommendation-System/
│
├── .devcontainer/          # Containerized development configuration scripts
│
├── Crop_recommendation.csv # Clean, structured soil and environmental tabular dataset
├── train_model.py          # Machine learning training, evaluation, and serialization script
├── crop_model.pkl          # Compressed, serialized model file (Generated production weights)
├── app.py                  # Streamlit user interface and prediction inference pipeline
├── requirements.txt        # System library dependency manifest
└── README.md               # Comprehensive system documentation and architecture layout