import json
import math

def get_corners(care_areas):
    ll=[]
    for x in care_areas:
        l=[]
        l1=[ x[0],x[1] ]
        l.append(l1)
        l2=[ x[0]+x[2],x[1] ]
        l.append(l2)
        l3=[ x[0],x[1]+x[3] ]
        l.append(l3)
        l4=[ x[0]+x[2],x[1]+x[3] ]
        l.append(l4)
        ll.append(l)
    return ll

def find_center(h1,h2,h3,h4,h5,h6,w,h):
    c1=(h1[0]+h2[0]+h3[0]+h4[0]+h5[0]+h6[0]+w*6)/6
    c2=(h1[1]+h2[1]+h3[1]+h4[1]+h5[1]+h6[1]+h*6)/6

    return [round(c1, 6), round(c2, 6)]

def main():
    with open("Milestone1_input.json","r") as f:
        data=json.load(f)
    # print(data)
    # x=data[0]
    # print(x)
    # print(x['side'])
    final=[]

    for x in data:
        side=x['side']
        stage_error=x['stage_error']
        target=x['coverage_target']
        care_areas=x['care_areas']

        corners=get_corners(care_areas)

        hex1=[ -side/2, math.sqrt(3)*side/2 ]
        hex2=[  side/2, math.sqrt(3)*side/2 ]
        hex3=[ -side/2, -math.sqrt(3)*side/2 ]
        hex4=[ side/2, -math.sqrt(3)*side/2 ]
        hex5=[ -side, 0 ]
        hex6=[ side, 0 ]

        # hex=[]
        # hex.append(hex1,hex2,hex3,hex4,hex5,hex6)

        final_hex=[]

        i=0

        for corner in corners:
            care= care_areas[i]
            i+=1

            c1=corner[0]
            c2=corner[1]
            c3=corner[2]
            c4=corner[3]

            step_w = side                    
            step_h = math.sqrt(3) * side     

            curr_y = c1[1]
            # n=1
            # while ( rect_w>hex_w and rect_h>hex_h ):
            #     n+=1
            #     hex_h+=hex_h
            #     hex_w+=hex_w
            #     h=find_center(hex1,hex2,hex3,hex4,hex5,hex6,care[2],care[3])
            #     final_hex.append(h)

            # print("n:",n)

            while curr_y < c3[1]:
                center_y = curr_y + (step_h / 2)
                
                curr_x = c1[0]
                while curr_x < c2[0]:
                    center_x = curr_x + (step_w / 2)
                    
                    h = find_center(hex1, hex2, hex3, hex4, hex5, hex6, center_x, center_y)
                    final_hex.append(h)
                    
                    curr_x += step_w
                curr_y += step_h

            # if not(c1[0]<=hex3[0] and c2[0]<=hex4[0] and c3[1]<=hex1[1] and c4[1]<=hex2[1]):
            #     h=find_center(hex1,hex2,hex3,hex4,hex5,hex6,care[2],care[3])
            #     final_hex.append(h)

        final.append(final_hex)
        # print("Care areas width and h :",care[2],care[3])

        # with open("output.json","w") as f:
        #     json.dump(final_hex,f,indent=2)

        # break
    with open("output.json","w") as f:
        json.dump(final,f,indent=2)

if __name__=="__main__":
    main()
