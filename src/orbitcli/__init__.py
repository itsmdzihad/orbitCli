def takeInput(placeHolder):
    userInput = input(f"{placeHolder}: ").strip()
    return userInput


def main() -> None:
    index = 1
    id = 0
    database = list()

    while True:
        value = takeInput(
            f"{'Designation' if index == 1 else ('Calendar date' if index == 2 else 'Dist')}"
        ).strip()

        if index == 1 and value.lower() != "stop":
            database.append({"Des": value})
            index += 1
        elif index == 2 and value.lower() != "stop":
            database[id]["cd"] = value
            index += 1
        elif index == 3 and value.lower() != "stop":
            database[id]["dist"] = float(value)
            database[id]["team"] = "A" if database[id]["dist"] <= 0.01 else "B"
            print(
                f"{'A' if database[id]['dist'] <= 0.01 else 'B'} | {database[id]['Des']} | {database[id]['cd']} | {database[id]['dist']:.8f} AU"
            )
            index = 1
            id += 1
        elif value.lower() == "stop":
            if index != 1:
                database.pop()
                break

    totalRecord = len(database)
    totalUniqueRecord = len({item["Des"] for item in database})

    team_a_dists = [item["dist"] for item in database if item["team"] == "A"]
    closest_idx = min(range(len(database)), key=lambda i: database[i]["dist"])

    team_b = sum(1 for item in database if item.get("team") == "B")

    print(
        f"{totalRecord} | {totalUniqueRecord} | {len(team_a_dists)} | {team_b} | Closest X | {'A' if database[closest_idx]['dist'] <= 0.01 else 'B'} | {database[closest_idx]['Des']} | {database[closest_idx]['cd']} | {database[closest_idx]['dist']:.8f} AU"
    )
