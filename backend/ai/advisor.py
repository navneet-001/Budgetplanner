import random

def get_advisor_response(query: str, user_context: dict) -> str:
    """
    Very simple rule-based advisor chatbot. In a real app,
    this would call OpenAI API or a local LLM.
    """
    query_lower = query.lower()
    
    if "save" in query_lower or "saving" in query_lower:
        return "To save more, try the 50/30/20 rule: 50% needs, 30% wants, 20% savings. Also, check your 'Entertainment' expenses to see if you can cut back."
    elif "invest" in query_lower:
        return "As a student, investing in skills is key! For money, consider low-cost index funds once you have an emergency fund of 3-6 months' expenses."
    elif "health" in query_lower or "score" in query_lower:
        score = user_context.get("health_score", "Unknown")
        return f"Your current financial health score is {score}. Try lowering discretionary spending to boost it."
    elif "budget" in query_lower:
        return "A good budget starts with tracking every expense. Make sure all your recent transactions are categorized correctly!"
    elif "debt" in query_lower or "loan" in query_lower:
        return "If you have student loans, try to pay off the ones with the highest interest rates first. This is called the 'avalanche' method."
    else:
        responses = [
            "That's a great question. Remember to keep tracking your expenses to stay on top of your budget.",
            "As an AI advisor, I recommend setting clear financial goals in the app to stay motivated.",
            "I'm here to help with budgeting, saving, and financial planning. Could you provide more details?",
            "Always aim to spend less than you earn. It sounds simple, but consistency is the hard part!"
        ]
        return random.choice(responses)
