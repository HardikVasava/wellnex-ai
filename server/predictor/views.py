from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
import pandas as pd
import numpy as np
import joblib
from tensorflow.keras.models import load_model
from datetime import datetime

# Load model and preprocessor
MODEL_PATH = '../model-training/models/lifestyle_model.keras'
PREPROCESSOR_PATH = '../model-training/models/preprocessor_lifestyle.joblib'

try:
    model = load_model(MODEL_PATH)
    preprocessor = joblib.load(PREPROCESSOR_PATH)
except Exception as e:
    model = None
    preprocessor = None

categorical_features = ['Gender', 'Exercise Level', 'Diet Type', 'Stress Level']
numerical_features = ['Age','Sleep Hours','Work Hours per Week','Screen Time per Day (Hours)','Social Interaction Score','Happiness Score']
features_to_use = numerical_features + categorical_features + ['Lifestyle Score', 'Sleep*Stress', 'Work*Happiness']

def validate_input(data):
    missing = [f for f in (numerical_features + categorical_features) if f not in data]
    if missing:
        return False, missing
    return True, None

def predict_lifestyle_index(df):
    df_enc = df.copy()
    for col in categorical_features:
        df_enc[col] = df_enc.get(col, -1)
        df_enc[col] = pd.Categorical(df_enc[col]).codes
    df_enc['Lifestyle Score'] = df_enc['Exercise Level'] + df_enc['Diet Type'] + df_enc['Sleep Hours'] + df_enc['Happiness Score'] + df_enc['Social Interaction Score']
    df_enc['Sleep*Stress'] = df_enc['Sleep Hours'] * df_enc['Stress Level']
    df_enc['Work*Happiness'] = df_enc['Work Hours per Week'] * df_enc['Happiness Score']
    for col in features_to_use:
        if col not in df_enc.columns:
            df_enc[col] = np.nan
    X_input = preprocessor.transform(df_enc[features_to_use])
    return float(model.predict(X_input, verbose=0)[0][0])

def generate_lifestyle_advice(score):
    if score >= 40:
        return "Excellent", "✅ Excellent lifestyle!"
    elif score >= 30:
        return "Good", "💪 Doing well!"
    elif score >= 20:
        return "Moderate", "⚖️ Needs improvement"
    else:
        return "Poor", "🚨 Urgent improvement needed"

# ----------------- Personalized Recommendations -----------------
def personalized_recommendations(data):
    recommendations = []
    
    # Sleep trend recommendation
    if 'sleep_trend' in data:
        sleep_trend = data['sleep_trend']  # Expected input: a change in sleep hours (positive or negative)
        if sleep_trend < 0:
            recommendations.append("Your average sleep dropped 1 hour this week — try adjusting bedtime by 30 minutes.")
    
    # Protein intake (example meal-related advice)
    if 'protein_intake' in data:
        if data['protein_intake'] < 50:  # Assuming 50g is the recommended intake
            recommendations.append("Based on your meals, your protein intake is below goal. Consider adding more protein-rich foods like chicken, tofu, or legumes.")
    
    return recommendations

# ----------------- Predictive Analytics -----------------
def predict_weight_trends(data):
    # Placeholder function for predictive analytics (e.g., weight trend predictions)
    if 'weight_trend' in data:
        weight_trend = data['weight_trend']
        if weight_trend > 0:
            return "You may be gaining weight. Consider adjusting your diet and exercise routine."
        elif weight_trend < 0:
            return "You may be losing weight. Keep an eye on your nutrition to maintain a balanced diet."
        else:
            return "Your weight has been stable. Keep up the good work!"
    return "No weight trend data provided."

def predict_energy_levels(data):
    # Placeholder function for energy level predictions
    if 'energy_trend' in data:
        energy_trend = data['energy_trend']
        if energy_trend < 3:
            return "Your energy levels are low. Consider improving your sleep hygiene and diet."
        elif energy_trend > 7:
            return "Your energy levels are high! Keep maintaining your healthy habits."
        else:
            return "Your energy levels are average. A balanced diet and exercise can help boost it."
    return "No energy trend data provided."

# ----------------- Views -----------------
@api_view(['GET'])
def home(request):
    return Response({
        "message": "Welcome to Lifestyle Predictor API",
        "timestamp": datetime.utcnow()
    }, status=200)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def predict(request):
    if model is None or preprocessor is None:
        return Response({"error":"Model not loaded"}, status=500)
    
    data = request.data
    valid, missing = validate_input(data)
    if not valid:
        return Response({"error": f"Missing fields: {', '.join(missing)}"}, status=400)
    
    df = pd.DataFrame([data])
    score = predict_lifestyle_index(df)
    category, advice = generate_lifestyle_advice(score)

    # Generate personalized recommendations based on user data
    recommendations = personalized_recommendations(data)
    
    # Predictive analytics for weight and energy levels
    weight_advice = predict_weight_trends(data)
    energy_advice = predict_energy_levels(data)
    
    return Response({
        "timestamp": datetime.utcnow(),
        "predicted_lifestyle_index": round(score, 2),
        "category": category,
        "advice": advice,
        "personalized_recommendations": recommendations,
        "weight_advice": weight_advice,
        "energy_advice": energy_advice
    }, status=200)
