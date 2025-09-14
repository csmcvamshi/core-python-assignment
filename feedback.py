def positive_feedback_percentage(ratings):
    if not ratings:
        return 0
    positive = sum(1 for r in ratings if r >= 4)
    return (positive / len(ratings)) * 100

ratings = eval(input("ratings = "))

percentage = positive_feedback_percentage(ratings)

print("Positive Feedback:", str(round(percentage, 2)) + "%")
