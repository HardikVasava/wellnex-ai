from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import FAQUsage
from transformers import pipeline
import torch
from django.utils import timezone

# GPU setup
device = 0 if torch.cuda.is_available() else -1

# Hugging Face Q&A model
qa_pipeline = pipeline(
    "question-answering",
    model="deepset/roberta-base-squad2",
    device=device
)

FAQ_CONTEXT = """
A healthy lifestyle includes:
- Eating a balanced diet with fruits, vegetables, and whole grains.
- Exercising at least 30 minutes daily.
- Drinking enough water.
- Getting 7–9 hours of sleep per night.
- Managing stress with mindfulness or yoga.
- Avoiding smoking and limiting alcohol and caffeine.
"""

MEAL_SUGGESTIONS = """
Here are some meal suggestions for a healthy diet:
- Breakfast: Oatmeal with fruits, a smoothie with spinach, or avocado toast with eggs.
- Lunch: A salad with grilled chicken, quinoa, and mixed greens, or a vegetable stir-fry with tofu.
- Dinner: Grilled salmon with steamed vegetables, or a chickpea curry with brown rice.
- Snacks: Fresh fruit, nuts, yogurt, or hummus with carrots and cucumbers.
"""

MOTIVATION = """
Remember, health is a journey, not a destination. Progress may be slow, but persistence pays off.
Keep up the good work! You're doing amazing.
"""

REMINDERS = """
- Drink water regularly throughout the day.
- Take breaks to stretch or move every hour.
- Get enough sleep—aim for 7–9 hours per night.
- Keep a positive mindset—your health is worth it!
"""

DAILY_LIMIT = 30  # Max questions per user per day

class HealthFAQView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        today = timezone.now().date()

        # Get or create usage entry for today
        usage, created = FAQUsage.objects.get_or_create(user=user, date=today)

        # Check daily limit
        if usage.count >= DAILY_LIMIT:
            return Response(
                {"error": f"You have reached your daily limit of {DAILY_LIMIT} questions."},
                status=status.HTTP_429_TOO_MANY_REQUESTS
            )

        question = request.data.get("question")
        if not question:
            return Response({"error": "Question is required"}, status=status.HTTP_400_BAD_REQUEST)

        # Meal suggestions and motivation/reminders handling
        if "meal" in question.lower():
            return Response({
                "question": question,
                "answer": MEAL_SUGGESTIONS,
                "remaining": DAILY_LIMIT - usage.count
            }, status=status.HTTP_200_OK)
        
        if "motivation" in question.lower():
            return Response({
                "question": question,
                "answer": MOTIVATION,
                "remaining": DAILY_LIMIT - usage.count
            }, status=status.HTTP_200_OK)
        
        if "reminder" in question.lower():
            return Response({
                "question": question,
                "answer": REMINDERS,
                "remaining": DAILY_LIMIT - usage.count
            }, status=status.HTTP_200_OK)

        # Get answer from Hugging Face model for health-related questions
        result = qa_pipeline(question=question, context=FAQ_CONTEXT)
        answer = result.get('answer', "Sorry, I don't know the answer.")

        # Increment usage count
        usage.count += 1
        usage.save()

        return Response({
            "question": question,
            "answer": answer,
            "remaining": DAILY_LIMIT - usage.count
        }, status=status.HTTP_200_OK)
