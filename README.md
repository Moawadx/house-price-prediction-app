# 🏠 End-to-End House Price Prediction Web Application

An end-to-end Machine Learning web application designed to predict house prices with high accuracy based on property features, dimensions, specifications, and regional locations.

Built with **Python**, **FastAPI** for the backend architecture, and **Streamlit** for an interactive, modern user interface.

---

## 📸 Key Features

- **Interactive UI**: Modern, dark-mode themed interface built using Streamlit and custom CSS styling.
- **Real-Time Predictions**: Fast RESTful API powered by FastAPI for quick inference.
- **Dynamic Feature Selection**: Dropdown selections dynamically synced with trained categories and location features.
- **Data Validation**: Strict request payload schema validation using Pydantic.
- **Geospatial & Interactive Visuals**: Embedded location mapping using Folium.

---

## 🛠️ Tech Stack & Tools

- **Language**: Python 3.10+
- **Machine Learning**: Scikit-Learn, Pandas, NumPy, Joblib
- **Backend API**: FastAPI, Uvicorn, Pydantic
- **Frontend UI**: Streamlit, Folium, Streamlit-Folium
- **Version Control**: Git & GitHub

---

## 📁 Project Structure

```text
house-price-project/
│
├── app/
│   ├── main.py              # FastAPI application & API endpoints
│   ├── streamlit_app.py     # Streamlit web application interface
│   └── models/              # Trained ML model and encoders / scalers (.pkl)
│
├── data/
│   └── house_prices.csv     # Property Dataset used for training
│
├── notebooks/
│   └── model_training.ipynb # Data cleaning, EDA, & ML Pipeline training
│
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

---

## 🚀 Getting Started

Follow these instructions to set up and run the project locally on your machine.

### 1. Prerequisites
Ensure you have Python installed on your system.

### 2. Clone the Repository
```bash
git clone https://github.com/your-username/house-price-project.git
cd house-price-project
```

### 3. Install Dependencies
Create a virtual environment (optional but recommended) and install required libraries:
```bash
pip install -r requirements.txt
```

---

## 🏃 Running the Application

The application requires running both the **FastAPI Backend** and the **Streamlit Frontend**.

### Step 1: Start the Backend (FastAPI Server)
Run the following command in your terminal:
```bash
uvicorn app.main:app --reload
```
The FastAPI backend will run at `http://127.0.0.1:8000`. You can test interactive API documentation at `http://127.0.0.1:8000/docs`.

### Step 2: Start the Frontend (Streamlit App)
Open a **new terminal window** and run:
```bash
streamlit run app/streamlit_app.py
```
The application will automatically open in your default browser at `http://localhost:8501`.

---

## 📡 API Endpoints Summary

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check endpoint |
| `GET` | `/locations` | Retrieves list of supported property locations |
| `POST` | `/predict` | Accepts JSON property features and returns estimated price |

---

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).
