def score_deal(cashflow, renovation_cost):
    score = 50

    if cashflow > 2000:
        score += 30
    elif cashflow > 1000:
        score += 20
    elif cashflow > 500:
        score += 10

    if renovation_cost < 10000:
        score += 20
    elif renovation_cost < 20000:
        score += 10

    return min(score, 100)