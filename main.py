import random
import math
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

def rrt_solve(d, q_init:tuple, step, k):
    G = [q_init] #the rrt
    parents = {q_init:None}

    for i in range(k):
        #New random point on graph

        x = random.uniform(*d[0])
        y = random.uniform(*d[1])
        q_rand = (x,y)

        #find closest vertex
        q_near = find_nearest(q_rand,G)
        q_new = find_new(q_near, q_rand, step)

        parents[q_new] = q_near #tree
        G.append(q_new)
    return G, parents

def find_nearest(rand_pt, G):
    #math.dist -> euclidean dist between points
    nearest = G[0]
    best_dist = math.dist(rand_pt, nearest)

    for pt in G[1:]:
        d = math.dist(rand_pt, pt)
        if (d < best_dist):
            nearest = pt
            best_dist = d
    return nearest

def find_new(q_near, q_rand, step):
    dx = q_rand[0] - q_near[0]
    dy = q_rand[1] - q_near[1]
    #sqrt dx^2 + dy^2 
    dist = math.sqrt(dx*dx+ dy*dy)

    if dist == 0:
        return q_near
    
    ux = dx / dist
    uy = dy / dist

    new_x = q_near[0] + step * ux
    new_y = q_near[1] + step * uy

    return (new_x, new_y)
            
def display(pt_list, parents, d):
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

    #zoom in
    x, y = zip(*pt_list)

    ax.set_xlim(min(x), max(x))
    ax.set_ylim(min(y), max(y))
    plt.show()

if  __name__ == "__main__":
    #the first implent
    d = [(0,100), (0,100)] #dimensions
    q_init = (50,50) #init config (first point)
    step = 1
    k = 100 #num verticies

    g, parents = rrt_solve(d, q_init, step, k)
    display(g, parents, d)



    #find closest point of the circle to collision vertex