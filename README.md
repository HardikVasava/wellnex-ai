# 🧠 Wellnex-AI

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Django 3.2+](https://img.shields.io/badge/django-3.2+-green.svg)](https://www.djangoproject.com/)
[![TensorFlow 2.x](https://img.shields.io/badge/tensorflow-2.x-orange.svg)](https://www.tensorflow.org/)
[![Code style: PEP8](https://img.shields.io/badge/code%20style-PEP8-brightgreen.svg)](https://www.python.org/dev/peps/pep-0008/)

**AI-Powered Mental Health & Lifestyle Intelligence Platform**

*Empowering users to optimize their lifestyle through data-driven insights and personalized recommendations*

[Features](#-features) • [Quick Start](#-quick-start) • [API Docs](#-api-documentation) • [Model Architecture](#-model-architecture) • [Contributing](#-contributing)

</div>

---

## 📖 Overview

**Wellnex-AI** is an advanced machine learning system that predicts and analyzes lifestyle factors affecting mental health and overall well-being. Built with TensorFlow and Django, the platform leverages deep neural networks and natural language processing to deliver personalized health insights, predictive analytics, and actionable recommendations.

### 🎯 Core Capabilities

- **🔮 Lifestyle Prediction**: Deep learning model predicting lifestyle quality from 10+ lifestyle parameters
- **📊 Predictive Analytics**: Trend forecasting for weight, energy levels, and wellness metrics
- **💡 Personalized Recommendations**: AI-driven advice tailored to individual user profiles
- **🤖 Health Q&A**: NLP-powered responses to health questions using Hugging Face Transformers
- **🔐 Secure Authentication**: JWT-based user management with rate limiting
- **📈 Daily Tracking**: Monitor progress with historical data visualization

---

## ✨ Features

### Machine Learning Pipeline

<table>
<tr>
<td width="50%">

**Neural Network Model**
- 128 → 64 → 32 architecture
- Dropout regularization (0.2)
- Early stopping for optimal training
- MSE loss with MAE metrics
- R² Score: ~0.9937 on test data

</td>
<td width="50%">

**Data Processing**
- Automated missing value handling
- MinMax scaling for numerical features
- One-hot encoding for categorical data
- Feature engineering (interaction terms)
- Pipeline-based preprocessing

</td>
</tr>
</table>

### API Endpoints

```python
# Lifestyle Prediction
POST /api/predict/              # Predict lifestyle quality index
GET  /api/predictions/history/  # View prediction history

# User Management
POST /api/users/register/       # Register new user
GET  /api/users/profile/        # View profile
PUT  /api/users/update-profile/ # Update profile
DELETE /api/users/delete-profile/ # Delete account

# Authentication
POST /api/login/                # Get JWT tokens
POST /api/logout/               # Invalidate token
POST /api/token/refresh/        # Refresh access token

# Health & Wellness
POST /api/faq/                  # Ask health questions (30/day limit)
```

### Advanced Features

- **Sleep Trend Analysis**: Track sleep patterns and receive optimization suggestions
- **Nutrition Tracking**: Protein intake monitoring with meal recommendations
- **Weight Prediction**: Forecast weight trends based on lifestyle data
- **Energy Level Forecasting**: Predict energy fluctuations and receive proactive advice
- **Rate Limiting**: 30 questions per day per user to ensure fair usage

---

## 🚀 Quick Start

### Prerequisites

```bash
# System Requirements
Python 3.7+
pip 21.0+
virtualenv (recommended)

# Optional: GPU support
CUDA 11.x (for TensorFlow GPU)
cuDNN 8.x
```

### Installation

```bash
# 1. Clone repository
git clone https://github.com/HardikVasava/wellnex-ai.git
cd wellnex-ai

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up database
python manage.py migrate

# 5. Create superuser (optional)
python manage.py createsuperuser

# 6. Run development server
python manage.py runserver
```

The API will be available at `http://localhost:8000`

### Environment Configuration

Create a `.env` file in the project root:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DATABASE_URL=sqlite:///db.sqlite3

# JWT Configuration
JWT_ACCESS_TOKEN_LIFETIME=60
JWT_REFRESH_TOKEN_LIFETIME=1440

# Model Paths
MODEL_PATH=./models/lifestyle_model.keras
PREPROCESSOR_PATH=./models/preprocessor_lifestyle.joblib

# Rate Limiting
FAQ_DAILY_LIMIT=30
API_RATE_LIMIT=100

# GPU Settings (optional)
USE_GPU=False
```

---

## 💻 Usage Examples

### 1. Lifestyle Prediction

**Request:**
```bash
curl -X POST http://localhost:8000/api/predict/ \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "Age": 28,
    "Gender": "Female",
    "Exercise Level": "Moderate",
    "Diet Type": "Balanced",
    "Sleep Hours": 7.5,
    "Stress Level": "Medium",
    "Work Hours per Week": 40,
    "Screen Time per Day (Hours)": 3.5,
    "Social Interaction Score": 7,
    "Happiness Score": 8
  }'
```

**Response:**
```json
{
  "timestamp": "2024-11-08T10:30:00Z",
  "predicted_lifestyle_index": 35.67,
  "category": "Good",
  "advice": "💪 Doing well!",
  "personalized_recommendations": [
    "Your average sleep dropped 1 hour this week — try adjusting bedtime by 30 minutes.",
    "Based on your meals, your protein intake is below goal. Consider adding more protein-rich foods."
  ],
  "weight_advice": "Your weight has been stable. Keep up the good work!",
  "energy_advice": "Your energy levels are average. A balanced diet and exercise can help boost it."
}
```

### 2. User Registration

```python
import requests

response = requests.post(
    "http://localhost:8000/api/users/register/",
    json={
        "username": "john_doe",
        "email": "john@example.com",
        "password": "SecurePass123!",
        "first_name": "John",
        "last_name": "Doe"
    }
)
print(response.json())
```

### 3. Health FAQ

```bash
curl -X POST http://localhost:8000/api/faq/ \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What are the benefits of regular exercise for mental health?"
  }'
```

**Response:**
```json
{
  "question": "What are the benefits of regular exercise for mental health?",
  "answer": "Exercising at least 30 minutes daily helps improve mood, reduce stress, and enhance overall mental well-being.",
  "remaining": 29
}
```

---

## 🏗️ Project Structure

```
wellnex-ai/
├── model-training/              # ML model development
│   ├── data/
│   │   └── Mental_Health_Lifestyle_Dataset.csv
│   ├── models/
│   │   ├── lifestyle_model.keras
│   │   └── preprocessor_lifestyle.joblib
│   └── notebooks/
│       └── lifestyle_prediction.ipynb
│
├── server/                         # Django REST API
│   ├── views/
│   │   ├── user_views.py       # User management
│   │   ├── prediction_views.py # ML predictions
│   │   └── faq_views.py        # Health Q&A
│   ├── serializers.py
│   ├── models.py
│   └── urls.py
│
├── config/                      # Django configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── requirements.txt             # Python dependencies
├── manage.py                    # Django CLI
├── .env.example                 # Environment template
└── README.md
```

---

## 🧪 Model Architecture

### Neural Network Design

```python
Sequential([
    Dense(128, input_dim=input_features, activation='relu'),
    Dropout(0.2),
    Dense(64, activation='relu'),
    Dropout(0.2),
    Dense(32, activation='relu'),
    Dense(1, activation='linear')  # Regression output
])
```

### Training Configuration

| Parameter | Value |
|-----------|-------|
| **Optimizer** | Adam (lr=0.001) |
| **Loss Function** | Mean Squared Error (MSE) |
| **Metrics** | MAE, R² Score |
| **Batch Size** | 32 |
| **Epochs** | 100 (with early stopping) |
| **Validation Split** | 20% |
| **Early Stopping** | Patience=10, restore_best_weights=True |

### Feature Engineering

**Input Features (10):**
- Age, Sleep Hours, Work Hours/Week, Screen Time/Day
- Social Interaction Score, Happiness Score
- Gender, Exercise Level, Diet Type, Stress Level

**Engineered Features (3):**
- `Lifestyle Score` = Exercise + Diet + Sleep + Happiness + Social
- `Sleep*Stress` = Sleep Hours × Stress Level
- `Work*Happiness` = Work Hours × Happiness Score

### Model Performance

```
Training Results:
├── R² Score: 0.9937
├── MAE: 0.2635
├── RMSE: 0.3351
└── Training Time: ~45 seconds (CPU)
```

---

## 📚 API Documentation

### Authentication Flow

```mermaid
sequenceDiagram
    User->>API: POST /api/users/register/
    API->>User: User Created
    User->>API: POST /api/login/
    API->>User: JWT Tokens (access, refresh)
    User->>API: POST /api/predict/ (with token)
    API->>User: Prediction Results
```

### Endpoint Reference

<details>
<summary><b>🔐 Authentication Endpoints</b></summary>

#### Register User
```http
POST /api/users/register/
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "SecurePass123!",
  "first_name": "John",
  "last_name": "Doe"
}
```

#### Login
```http
POST /api/login/
Content-Type: application/json

{
  "username": "john_doe",
  "password": "SecurePass123!"
}

Response:
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### Logout
```http
POST /api/logout/
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "refresh": "YOUR_REFRESH_TOKEN"
}
```

</details>

<details>
<summary><b>🔮 Prediction Endpoints</b></summary>

#### Predict Lifestyle Quality
```http
POST /api/predict/
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "Age": 28,
  "Gender": "Female",
  "Exercise Level": "Moderate",
  "Diet Type": "Balanced",
  "Sleep Hours": 7.5,
  "Stress Level": "Medium",
  "Work Hours per Week": 40,
  "Screen Time per Day (Hours)": 3.5,
  "Social Interaction Score": 7,
  "Happiness Score": 8,
  "sleep_trend": -1.0,      # Optional: change in sleep hours
  "protein_intake": 45,      # Optional: daily protein (grams)
  "weight_trend": 0.5,       # Optional: weight change (kg)
  "energy_trend": 6          # Optional: energy level (1-10)
}
```

**Response Categories:**
- Score ≥ 40: "Excellent" ✅
- Score 30-39: "Good" 💪
- Score 20-29: "Moderate" ⚖️
- Score < 20: "Poor" 🚨

</details>

<details>
<summary><b>👤 User Management Endpoints</b></summary>

#### Get Profile
```http
GET /api/users/profile/
Authorization: Bearer YOUR_ACCESS_TOKEN
```

#### Update Profile
```http
PUT /api/users/update-profile/
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "first_name": "John",
  "last_name": "Doe",
  "email": "newemail@example.com"
}
```

#### Delete Account
```http
DELETE /api/users/delete-profile/
Authorization: Bearer YOUR_ACCESS_TOKEN
```

</details>

<details>
<summary><b>💬 Health FAQ Endpoints</b></summary>

#### Ask Health Question
```http
POST /api/faq/
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "question": "What foods should I eat for better sleep?"
}
```

**Special Keywords:**
- Contains "meal" → Returns meal suggestions
- Contains "motivation" → Returns motivational message
- Contains "reminder" → Returns health reminders
- Other questions → Uses Hugging Face Q&A model

**Rate Limit:** 30 questions per user per day

</details>

---

## 🛠️ Technology Stack

### Backend
- **Django 3.2+** - Web framework
- **Django REST Framework** - API development
- **djangorestframework-simplejwt** - JWT authentication

### Machine Learning
- **TensorFlow 2.x** - Deep learning framework
- **Scikit-learn** - Preprocessing and metrics
- **Pandas & NumPy** - Data manipulation
- **Joblib** - Model serialization

### NLP
- **Hugging Face Transformers** - Q&A model (roberta-base-squad2)
- **PyTorch** - Backend for transformers

### Data Visualization
- **Matplotlib** - Plotting
- **Seaborn** - Statistical visualizations

### Database
- **SQLite** - Development (default)
- **PostgreSQL** - Production (recommended)

---

## 📊 Dataset Information

**Source:** Mental Health & Lifestyle Dataset

**Features (12):**
- **Demographics:** Age, Gender, Country
- **Lifestyle:** Exercise Level, Diet Type, Sleep Hours
- **Work:** Work Hours per Week, Screen Time per Day
- **Mental Health:** Stress Level, Social Interaction Score, Happiness Score
- **Target:** Mental Health Condition

**Statistics:**
- Rows: 10,000+
- Missing Values: Handled via median/mode imputation
- Categorical Encoding: One-hot encoding for Gender, Exercise, Diet, Stress

---

## 🤝 Contributing

We welcome contributions from the community! Here's how you can help:

### Development Setup

```bash
# 1. Fork and clone
git clone https://github.com/YOUR_USERNAME/wellnex-ai.git
cd wellnex-ai

# 2. Create feature branch
git checkout -b feature/amazing-feature

# 3. Install dev dependencies
pip install -r requirements-dev.txt

# 4. Make changes and test
python manage.py test

# 5. Commit changes
git commit -m "Add: Amazing feature description"

# 6. Push to fork
git push origin feature/amazing-feature

# 7. Open Pull Request
```

### Code Standards

- Follow **PEP 8** style guidelines
- Write docstrings for all functions/classes
- Maintain test coverage > 80%
- Update documentation for API changes
- Use type hints where applicable

### Testing

```bash
# Run all tests
python manage.py test

# Run with coverage
coverage run --source='.' manage.py test
coverage report

# Run specific test
python manage.py test api.tests.test_predictions
```

### Commit Message Guidelines

```
Type: Brief description (50 chars max)

Detailed explanation if needed (wrap at 72 chars)

Types: Add, Update, Fix, Remove, Refactor, Docs, Test
```

---


## 🙏 Acknowledgments

### Core Technologies
- **[TensorFlow](https://tensorflow.org)** - Deep learning framework
- **[Django](https://djangoproject.com)** - Web framework
- **[Hugging Face](https://huggingface.co)** - Transformers library
- **[Scikit-learn](https://scikit-learn.org)** - ML utilities

### Inspiration
- Mental health research community
- Open-source ML/AI community
- Django and Python ecosystems

---

## 🗺️ Roadmap

- [ ] Mobile app integration (React Native)
- [ ] Real-time chat with health AI assistant
- [ ] Integration with wearable devices (Fitbit, Apple Watch)
- [ ] Multi-language support
- [ ] Advanced visualization dashboard
- [ ] Export reports in PDF format
- [ ] Social features (community challenges)
- [ ] Doctor consultation booking

---

<div align="center">

**Made with ❤️ by Hardik Vasava**

[⬆ Back to Top](#-wellnex-ai)

</div>