import random
import math
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

def rrt_solve(d, q_init:tuple, step, k, circles):
    G = [q_init] #the rrt
    parents = {q_init:None}

    # circles = [(20,30,5), (40,50,5), (80,80,5)]
    # circles = [(20,30), (40,50), (80,80)]


    for i in range(k):
        #New random point on graph

        x = random.uniform(*d[0])
        y = random.uniform(*d[1])
        q_rand = (x,y)

        #find closest vertex
        q_near = find_nearest(q_rand,G)
        q_new = find_new(q_near, q_rand, step)

        #check for collision
        if(check_collide(q_near,q_new,circles)):
            parents[q_new] = q_near #tree
            G.append(q_new)
        else:
            k +=  1
    return G, parents

# def check_collide2(q_near, q_new, circles):
#      #line is drawn between q_near and q_new
#     circle = find_nearest(q_new, circles) #find closes circle
#     # x,y,radi = circle
#     x,y = circle
#     slope = (q_new[1] - q_near[1]) / (q_new[0] - q_near[0])
#     y_int = q_near[1] - slope * q_near[0]

#     h = x
#     k = y
#     r = 5

#     dx = q_new[0] - q_near[0] #x cords
#     dy = q_new[1] - q_near[1] #y_cords

#     length_squared = dx**2 + dy**2

#     if length_squared == 0:
#         t = 0
#     else:
#         t = (
#             (h - q_near[0]) * dx +
#             (k - q_near[1]) * dy
#         ) / length_squared

#     t = max(0, min(1, t))

#     closest_x = q_near[0] + t * dx
#     closest_y = q_near[1] + t * dy

#     distance_squared = (
#         (closest_x - h)**2 +
#         (closest_y - k)**2
#     )
#     if distance_squared <= r**2:
#         return False
#     return True

def check_collide(q_near, q_new, circles):
    #line is drawn between q_near and q_new
    circle = find_nearest(q_new, circles) #find closes circle
    # x,y,radi = circle
    x,y,r = circle
    slope = (q_new[1] - q_near[1]) / (q_new[0] - q_near[0])
    y_int = q_near[1] - slope * q_near[0]

    m = slope
    c = y_int
    h = x
    k = y

    A = 1 + m**2
    B = 2 * (m * (c - k) - h)
    C = (h*h + (c - k)**2 - r**2)

    # Ax^2 + Bx + C = 0
    # discriminant B^2 -4 * A * C
    disc = (B**2) - (4 * A * C)

    circle = circle[:2]

    if(math.dist(q_new, circle) < r):
        return False
    if (disc == 0):
        #one intersec (tan line)
        t_values = [-B / (2 * A)]
        return False
    if(disc > 0):
        #2 intersect (secant line)
        return False
    if (disc < 0): #no intersection 
        return True
    # if one intercept -> find that point
    # if 2 intercepts ->find those points (use this to move away from circle)
    
def find_nearest(rand_pt, G):
    #math.dist -> euclidean dist between points
    nearest = G[0]
    best_dist = math.dist(rand_pt[:2], nearest[:2])

    for pt in G[1:]:
        d = math.dist(rand_pt, pt[:2])
        if (d < best_dist):
            nearest = pt
            best_dist = d
    return nearest

def find_new(q_near, q_rand, step):
    dx = q_rand[0] - q_near[0]
    dy = q_rand[1] - q_near[1]
    #sqrt dx^2 + dy^2 
    dist = math.sqrt(dx*dx+ dy*dy) #math.hypot 

    if dist == 0:
        return q_near
    
    ux = dx / dist
    uy = dy / dist

    new_x = q_near[0] + step * ux
    new_y = q_near[1] + step * uy

    return (new_x, new_y)
            
def display(pt_list, parents, d, circles):
    lines = []

    fig, ax = plt.subplots()
    # ax.plot(pt_list)

    ax.scatter(*zip(*pt_list), color='black', s=2)

    for pt in pt_list:
        pt_near = parents.get(pt)
        if(pt and pt_near is not None):
            lines.append([pt, pt_near])

    line_collection =  LineCollection(lines, colors="blue", linewidths=1)
    ax.add_collection(line_collection)

    circle = plt.Circle((20,30), 5, color='red', fill=True)
    circle1 = plt.Circle((40,50), 5, color='red', fill=True)
    circle2 = plt.Circle((80,80), 5, color='red', fill=True)

    for circle in circles: 
        ax.add_patch(plt.Circle(circle[:2], 5, color='red', fill=True))

    ax.set_aspect('equal', adjustable='box')

    ax.set_xlim(0,100)
    ax.set_ylim(0,100)
    plt.show()

def make_circles():
    circles = []
    ran = random.randint(*d[0])
    for i in range(ran):
        x = random.randint(*d[0])
        y = random.randint(*d[1])
        r = random.randint(0,10)
        circles.append((x,y,r))

    print(circles)
    return circles

    

if  __name__ == "__main__":
    #the first implent
    d = [(0,100), (0,100)] #dimensions
    q_init = (50,50) #init config (first point)
    step = 1
    k = 500 #num verticies

    circles = make_circles()
    #circles (x, y, radius)
    #list_circles = [(20,30,5), (40,50,5), (80,80,5)]
    g, parents = rrt_solve(d, q_init, step, k, circles)
    display(g, parents, d, circles)

    #find closest point of the circle to collision vertex