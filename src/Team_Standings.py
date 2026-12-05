teams = {}

for item in _items:
    match = item["json"]

    home = match["HomeTeam"]
    away = match["AwayTeam"]

    home_goals = int(match["FTHG"])
    away_goals = int(match["FTAG"])
    result = match["FTR"]

    if home not in teams:
        teams[home] = {
            "team": home,
            "MP": 0,
            "W": 0,
            "D": 0,
            "L": 0,
            "GF": 0,
            "GA": 0,
            "Pts": 0
        }

    if away not in teams:
        teams[away] = {
            "team": away,
            "MP": 0,
            "W": 0,
            "D": 0,
            "L": 0,
            "GF": 0,
            "GA": 0,
            "Pts": 0
        }

    teams[home]["MP"] += 1
    teams[away]["MP"] += 1

    teams[home]["GF"] += home_goals
    teams[home]["GA"] += away_goals

    teams[away]["GF"] += away_goals
    teams[away]["GA"] += home_goals

    if result == "H":
        teams[home]["W"] += 1
        teams[home]["Pts"] += 3
        teams[away]["L"] += 1

    elif result == "A":
        teams[away]["W"] += 1
        teams[away]["Pts"] += 3
        teams[home]["L"] += 1

    elif result == "D":
        teams[home]["D"] += 1
        teams[away]["D"] += 1
        teams[home]["Pts"] += 1
        teams[away]["Pts"] += 1

# Calculate goal difference
for team in teams.values():
    team["GD"] = team["GF"] - team["GA"]

# Sort by points, goal difference, then goals scored
table = sorted(
    teams.values(),
    key=lambda x: (x["Pts"], x["GD"], x["GF"]),
    reverse=True
)

# Add league position
output = []

for position, team in enumerate(table, start=1):
    team["Pos"] = position
    output.append({"json": team})

return output
