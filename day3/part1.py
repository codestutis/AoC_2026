
def main():
    with open("in.txt", "r") as file:
        lines = file.read().splitlines()
        total_squares = 0        
        for i, line in enumerate(lines[:-1]):
            for tleft, char in enumerate(line):
                if char != "#":
                    continue
                if tleft == len(line) - 1:
                    continue
                if "#" not in line[tleft+1:]:
                    continue
                for tright, rchar in enumerate(line[tleft+1:]):
                    if rchar != "#":
                        continue
                    tright += tleft + 1
                # tright = line[tleft+1:].find("#") + tleft + 1
                    side_length = tright - tleft
                    print(f"tleft: {tleft}, tright: {tright}, side length: {side_length}")
                    print(f"{i}: {line}")

                    if len(lines) <= i + side_length:
                        continue
                    bottom = lines[i+side_length]
                    print(f"{i+side_length}: {bottom}")
                    if bottom[tleft] == "#" and bottom[tright] == "#":
                        total_squares += 1
    print(f"total squares: {total_squares}")

                
            
    
if __name__ == '__main__':
    main()