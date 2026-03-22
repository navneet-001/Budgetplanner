def calculate_health_score(monthly_income: float, monthly_expenses: float, goals) -> dict:
    if monthly_income <= 0:
        return {"score": 0, "status": "Critical", "feedback": "No income reported."}

    savings_rate = (monthly_income - monthly_expenses) / monthly_income
    
    score = 50 # Base score
    
    # 1. Savings Rate component (Up to 30 points)
    if savings_rate >= 0.20: # saving 20%+
        score += 30
    elif savings_rate >= 0.10: # saving 10-20%
        score += 20
    elif savings_rate > 0:
        score += 10
    elif savings_rate < 0:
        score -= 20 # Penalize for overspending
        
    # 2. Expenses absolute value
    if monthly_expenses == 0:
        score += 5
        
    # 3. Goal progress component (Up to 20 points)
    if goals:
        progresses = [g.current_amount / g.target_amount if g.target_amount > 0 else 0 for g in goals]
        avg_progress = sum(progresses) / len(progresses)
        score += int(avg_progress * 20)
    
    # Cap score
    score = min(100, max(0, score))
    
    if score >= 80:
        status = "Excellent"
        feedback = "You are doing great! Keep up the good savings rate."
    elif score >= 60:
        status = "Good"
        feedback = "You have a solid foundation, but there's room to save more."
    elif score >= 40:
        status = "Fair"
        feedback = "Your expenses are high relative to your income. Try to cut back on non-essentials."
    else:
        status = "Poor"
        feedback = "You are overspending. Budgeting is highly recommended immediately."

    return {
        "score": score,
        "status": status,
        "feedback": feedback
    }
