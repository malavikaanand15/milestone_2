import sys

arg_v = sys.argv

print("=== Player Score Analytics ===")
if (len(arg_v) == 1):
    print(f"No score. Usage: python30 {arg_v[0]} <score1> <score2> ...")
else:
    list = []
    for arg in arg_v[1:]:
        try:
            list.append(int(arg))
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    if (len(list) == 0):
        print(
            "No scores provided. Usage: python3 ft_score_analytics.py  "
            "<score1> <score2> ...")
    else:
        total_players = len(list)
        total_score = sum(list)
        average_score = total_score / total_players
        high_score = max(list)
        low_score = min(list)
        score_range = high_score - low_score
        print(f"Scores processed: {list}")
        print(f"Total players: {total_players}")
        print(f"Total score: {total_score}")
        print(f"Average score: {average_score}")
        print(f"High score: {high_score}")
        print(f"Low score: {low_score}")
        print(f"Score range: {score_range}")
