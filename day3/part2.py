import numpy as np

def main():
    total_squares = 0

    with open("in.txt", "r") as file:
        lines = file.read().splitlines()
        print
        
        for tl_line_num, line in enumerate(lines[:-1]):
            for tl_col_num, tl in enumerate(line):
                if tl != "#":
                    continue
                for tr_line_offset, line2 in enumerate(lines[tl_line_num:-1]):
                    for tr_col_num, tr in enumerate(line2):
                        if  tr_col_num <= tl_col_num:
                            continue
                        if tr != "#":
                            continue
                        # tl = (tl_col_num, tl_line_num)
                        # tr = (l, k + i)
                        print("square:")
                        print(f"\ttop left: ({tl_col_num}, {tl_line_num}) -> {lines[tl_line_num][tl_col_num]}")
                        print(f"\ttop right: ({tr_col_num}, {tr_line_offset + tl_line_num}) -> {lines[tr_line_offset + tl_line_num][tr_col_num]}")
                        
                        distx = tr_col_num - tl_col_num
                        disty = tr_line_offset
                        
                        blx = tl_col_num - disty
                        bly = tl_line_num + distx
                         
                        brx = tr_col_num - disty
                        bry = (tr_line_offset + tl_line_num) + distx

                        # print(f"distx = {distx}")
                        # print(f"disty = {disty}")

                        # print(f"\tbottom left: ({blx}, {bly}) -> {lines[bly][blx]}")
                        # print(f"\tbottom right: ({brx}, {bry}) -> {lines[bry][brx]}")


                        if brx >= len(lines) or brx < 0:
                            continue
                        if blx >= len(lines) or blx < 0:
                            continue
                        if bry >= len(lines) or bry < 0:
                            continue
                        if bly >= len(lines) or bly < 0:
                            continue
                        if lines[bry][brx] == "#" and lines[bly][blx] == "#":
                            total_squares += 1
        print(f"total squares {total_squares}")
                        

                        
                    
                    
            
        
        
if __name__ == '__main__':
    main()