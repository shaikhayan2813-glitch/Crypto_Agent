from utils.agent import Agent

history = []

def feedback_tool(prediction, actual):
    correct = prediction == actual
    history.append(correct)

    accuracy = sum(history) / len(history)

    return {
        "correct": correct,
        "accuracy": round(accuracy, 2)
    }


feedback_agent = Agent(
    name="FeedbackAgent",
    description="Tracks prediction accuracy",
    tools=[feedback_tool],
)