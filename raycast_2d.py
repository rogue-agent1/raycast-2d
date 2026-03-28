#!/usr/bin/env python3
"""raycast_2d - Simple 2D raycasting renderer."""
import sys, math
MAP=[
    "########",
    "#......#",
    "#..##..#",
    "#......#",
    "#.#..#.#",
    "#......#",
    "#......#",
    "########",
]
def cast_ray(px, py, angle, world):
    dx,dy=math.cos(angle),math.sin(angle); x,y=px,py
    for _ in range(200):
        x+=dx*0.05; y+=dy*0.05
        mx,my=int(x),int(y)
        if 0<=my<len(world) and 0<=mx<len(world[0]) and world[my][mx]=="#":
            return math.sqrt((x-px)**2+(y-py)**2)
    return float('inf')
def render(px, py, angle, fov=60, w=60, h=20):
    chars=" .:-=+*#%@█"
    for col in range(w):
        ray_angle=angle-math.radians(fov/2)+math.radians(fov)*col/w
        dist=cast_ray(px, py, ray_angle, MAP)
        wall_h=min(h, int(h/(dist+0.01)))
        for row in range(h):
            if abs(row-h//2)<wall_h//2:
                shade=max(0,min(len(chars)-1, int((1-dist/8)*len(chars))))
                print(chars[shade],end="")
            else: print(" " if row<h//2 else ".",end="")
        print()
if __name__=="__main__":
    px,py=4.5,4.5; angle=0
    print("Map:"); [print(row) for row in MAP]; print()
    print(f"View from ({px},{py}) facing {math.degrees(angle):.0f}°:")
    render(px, py, angle)
