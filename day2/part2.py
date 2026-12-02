from collections import Counter
# roygbvroygbv
def main():
    waypoints = "roygbv" * 2
    total_distance = 0
    with open("input.txt", "r") as file:
        content = file.read()
        counts = Counter(content)
        new_instr = "r"
        new_instr += "r" * counts["r"]
        new_instr += "v" * counts["v"]
        new_instr += "b" * counts["b"]
        new_instr += "g" * counts["g"]
        new_instr += "y" * counts["y"]
        new_instr += "o" * counts["o"]
        print(new_instr)
        for i in range(len(new_instr) - 1):
            start = waypoints.index(new_instr[i])
            dist = waypoints[start+1:].index(new_instr[i+1]) + 1
            print(dist)
            total_distance += dist
            
    print(total_distance)


if __name__ == "__main__":
    main()