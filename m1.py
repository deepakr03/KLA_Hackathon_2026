# import json
# import math

# def get_corners(care_areas):
#     ll=[]
#     for x in care_areas:
#         l=[]
#         l1=[ x[0],x[1] ]
#         l.append(l1)
#         l2=[ x[0]+x[2],x[1] ]
#         l.append(l2)
#         l3=[ x[0],x[1]+x[3] ]
#         l.append(l3)
#         l4=[ x[0]+x[2],x[1]+x[3] ]
#         l.append(l4)
#         ll.append(l)
#     return ll

# def find_center(h1,h2,h3,h4,h5,h6,w,h):
#     c1=(h1[0]+h2[0]+h3[0]+h4[0]+h5[0]+h6[0]+w*6)/6
#     c2=(h1[1]+h2[1]+h3[1]+h4[1]+h5[1]+h6[1]+h*6)/6

#     return [c1,c2]

# def main():
#     with open("Milestone1_input.json","r") as f:
#         data=json.load(f)
#     final=[]
#     for x in data:
#         side=x['side']
#         stage_error=x['stage_error']
#         target=x['coverage_target']
#         care_areas=x['care_areas']

#         corners=get_corners(care_areas)

#         hex1=[ -side/2, math.sqrt(3)*side/2 ]
#         hex2=[ side/2, math.sqrt(3)*side/2 ]
#         hex3=[ -side/2, -math.sqrt(3)*side/2 ]
#         hex4=[ side/2, -math.sqrt(3)*side/2 ]
#         hex5=[ -side, 0 ]
#         hex6=[ side, 0 ]

#         final_hex=[]

#         i=0

#         for corner in corners:
#             care= care_areas[i]
#             i+=1

#             c1=corner[0]
#             c2=corner[1]
#             c3=corner[2]
#             c4=corner[3]

#             w=care[2]
#             h=care[3]

#             count=0

#             while count<100:

#                 h1=[hex1[0]+care[0],hex1[1]+care[1]]
#                 h2=[hex2[0]+care[0],hex2[1]+care[1]]
#                 h3=[hex3[0]+care[0],hex3[1]+care[1]]
#                 h4=[hex4[0]+care[0],hex4[1]+care[1]]
#                 h5=[hex5[0]+care[0],hex5[1]+care[1]]
#                 h6=[hex6[0]+care[0],hex6[1]+care[1]]

#                 if (c1[0]>=h3[0] and c2[0]<=h4[0] and c3[1]>=h3[1] and c4[1]<=h1[1]):
#                     h=find_center(h1,h2,h3,h4,h5,h6,w,h)
#                     final_hex.append(h)
#                     break

#                 elif (c1[0]>=h5[0] and c2[0]<=h6[0] and c3[1]>=h3[1] and c4[1]<=h1[1]):
#                     h=find_center(h1,h2,h3,h4,h5,h6,w,h)
#                     final_hex.append(h)
#                     break

#                 elif (c1[0]<h3[0] or c2[0]>h4[0]):
#                     hex1=[hex1[0]+side,hex1[1]]
#                     hex2=[hex2[0]+side,hex2[1]]
#                     hex3=[hex3[0]+side,hex3[1]]
#                     hex4=[hex4[0]+side,hex4[1]]
#                     hex5=[hex5[0]+side,hex5[1]]
#                     hex6=[hex6[0]+side,hex6[1]]

#                 else:
#                     hex1=[hex1[0],hex1[1]-side]
#                     hex2=[hex2[0],hex2[1]-side]
#                     hex3=[hex3[0],hex3[1]-side]
#                     hex4=[hex4[0],hex4[1]-side]
#                     hex5=[hex5[0],hex5[1]-side]
#                     hex6=[hex6[0],hex6[1]-side]

#                 count+=1

#         print(final_hex)
#         print("Care areas width and h :",care[2],care[3])
#         # break
#         final.append(final_hex)
#     with open("output2.json","w") as f:
#         json.dump(final,f,indent=2)
# if __name__=="__main__":
#     main()

import json
import math


def get_corners(care_areas):
    ll = []

    for x in care_areas:
        l = []

        l1 = [x[0], x[1]]
        l.append(l1)

        l2 = [x[0] + x[2], x[1]]
        l.append(l2)

        l3 = [x[0], x[1] + x[3]]
        l.append(l3)

        l4 = [x[0] + x[2], x[1] + x[3]]
        l.append(l4)

        ll.append(l)

    return ll


def find_center(h1, h2, h3, h4, h5, h6, w, h):
    c1 = (h1[0] + h2[0] + h3[0] + h4[0] + h5[0] + h6[0]) / 6
    c2 = (h1[1] + h2[1] + h3[1] + h4[1] + h5[1] + h6[1]) / 6

    return [c1, c2]


def check_intersection(cx, cy, side, care):
    x, y, w, h = care

    hexagon = [
        [cx - side, cy],
        [cx - side / 2, cy + math.sqrt(3) * side / 2],
        [cx + side / 2, cy + math.sqrt(3) * side / 2],
        [cx + side, cy],
        [cx + side / 2, cy - math.sqrt(3) * side / 2],
        [cx - side / 2, cy - math.sqrt(3) * side / 2]
    ]

    rectangle = [
        [x, y],
        [x + w, y],
        [x, y + h],
        [x + w, y + h]
    ]

    axes = [
        [1, 0],
        [0, 1],
        [math.sqrt(3), 1],
        [math.sqrt(3), -1]
    ]

    for ax, ay in axes:
        h_values = [p[0] * ax + p[1] * ay for p in hexagon]
        r_values = [p[0] * ax + p[1] * ay for p in rectangle]

        if max(h_values) < min(r_values) - 1e-9:
            return False

        if max(r_values) < min(h_values) - 1e-9:
            return False

    return True


def main():
    with open("Milestone1_input.json", "r") as f:
        data = json.load(f)

    output = []

    for x in data:

        side = x['side']
        stage_error = x['stage_error']
        target = x['coverage_target']
        care_areas = x['care_areas']

        corners = get_corners(care_areas)

        hex1 = [-side / 2, math.sqrt(3) * side / 2]
        hex2 = [side / 2, math.sqrt(3) * side / 2]
        hex3 = [-side / 2, -math.sqrt(3) * side / 2]
        hex4 = [side / 2, -math.sqrt(3) * side / 2]
        hex5 = [-side, 0]
        hex6 = [side, 0]

        final_hex = []

        seen = set()

        for i, corner in enumerate(corners):

            care = care_areas[i]

            h = find_center(
                hex1, hex2, hex3,
                hex4, hex5, hex6,
                care[2], care[3]
            )

            cx = care[0] + care[2] / 2
            cy = care[1] + care[3] / 2

            step_x = 1.5 * side
            step_y = math.sqrt(3) * side

            start_i = math.floor((care[0] - cx - side) / step_x) - 1
            end_i = math.ceil((care[0] + care[2] - cx + side) / step_x) + 1

            for i in range(start_i, end_i + 1):

                hx = cx + i * step_x

                offset = (i % 2) * step_y / 2

                start_j = math.floor(
                    (care[1] - cy - math.sqrt(3) * side / 2 - offset) / step_y
                ) - 1

                end_j = math.ceil(
                    (care[1] + care[3] - cy + math.sqrt(3) * side / 2 - offset) / step_y
                ) + 1

                for j in range(start_j, end_j + 1):

                    hy = cy + j * step_y + offset

                    if check_intersection(hx, hy, side, care):

                        key = (round(hx, 8), round(hy, 8))

                        if key not in seen:
                            final_hex.append([hx, hy])
                            seen.add(key)

        output.append(final_hex)

    # print(json.dumps(output, indent=4))
    with open("output3.json","w") as f:
        json.dump(output,f,indent=2)

if __name__ == "__main__":
    main()