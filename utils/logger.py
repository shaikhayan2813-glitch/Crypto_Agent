def log_result(asset, pred, decision, actual, feedback):
    with open("results.txt", "a") as f:
        f.write(f"{asset} | {pred} | {decision} | {actual} | {feedback}\n")