#!/usr/bin/env python3
"""boids_sim - Boids flocking simulation (Reynolds 1987)."""
import sys, random, math
class Boid:
    def __init__(self, x, y): self.x=x; self.y=y; self.vx=random.uniform(-1,1); self.vy=random.uniform(-1,1)
def simulate(n=30, w=60, h=25, steps=100):
    boids = [Boid(random.uniform(0,w), random.uniform(0,h)) for _ in range(n)]
    import time, os
    for step in range(steps):
        for b in boids:
            cx=cy=sx=sy=ax=ay=nc=0
            for o in boids:
                if o is b: continue
                d = math.hypot(b.x-o.x, b.y-o.y)
                if d < 10: cx+=o.x; cy+=o.y; sx+=o.vx; sy+=o.vy; nc+=1
                if d < 3: ax+=b.x-o.x; ay+=b.y-o.y
            if nc:
                b.vx+=(cx/nc-b.x)*0.005+(sx/nc-b.vx)*0.05
                b.vy+=(cy/nc-b.y)*0.005+(sy/nc-b.vy)*0.05
            b.vx+=ax*0.05; b.vy+=ay*0.05
            speed = math.hypot(b.vx, b.vy)
            if speed > 2: b.vx*=2/speed; b.vy*=2/speed
            b.x=(b.x+b.vx)%w; b.y=(b.y+b.vy)%h
        os.system("clear" if os.name!="nt" else "cls")
        grid = [[" "]*w for _ in range(h)]
        for b in boids:
            r,c=int(b.y)%h, int(b.x)%w; grid[r][c]="*"
        for row in grid: print("".join(row))
        print(f"Step {step+1}/{steps} | {n} boids")
        time.sleep(0.05)
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    steps = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    simulate(n, steps=steps)
