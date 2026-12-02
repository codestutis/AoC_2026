def main():
    waypoints = "roygbv" * 2
    curr_waypoint = "r"
    total_distance = 0
    with open("input.txt", "r") as file:
        content = file.read()
        for char in content:
            start = waypoints.index(curr_waypoint)
            dist = waypoints[start+1:].index(char)
            curr_waypoint = waypoints[start+1:][dist]
            total_distance += dist + 1
    print(total_distance)


if __name__ == "__main__":
    main()