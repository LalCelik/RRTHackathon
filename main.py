import random
import math
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

def rrt_solve(D, q_init:tuple, step, k):
    G = [q_init] #the rrt

    #New random point on graph
    x = random.uniform(0,100)
    y = random.uniform(0,100)
    q_rand = (x,y)

    #find closest vertex
    q_near = find_nearest(q_rand,G)
    q_new = find_new(q_near, q_rand, step)
    G.append(q_new)
    return G

def find_nearest(rand_pt, G):
    #math.dist -> euclidean dist between points
    nearest = ()
    for pt in G:
        if (math.dist(nearest, pt) > math.dist(rand_pt, pt)):
            nearest = rand_pt
    return nearest

def find_new(q_near, q_rand, step):
    #unitvec = qrand - qnear / || qrand - qnear ||
    #qnew = qnear + step * unitvec
    vec = q_rand[0] - q_near[0] / math.abs(q_rand[1] - q_near[1])
    return q_near + step * vec

def display(pt_list, d):
    pt_list = [(0,0), (5,10), (10,40)]
    pt_list1 = [(0,0), (5,10), (10,40)]


    fig, ax = plt.subplots()
    ax.plot(pt_list)
    line_collection =  LineCollection([pt_list, pt_list1], colors="blue", linewidths=4)
    ax.add_collection(line_collection)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)

    plt.show()


if  __name__ == "__main__":
    #the first implent
    d = 100 #dimensions
    q_init = (50,500) #init config (first point)
    step = 1
    k = 5 #num verticies

    #rrt = rrt_solve(d, q_init, step, k) 
    list = [(0,0), (10,10)]
    display(list, 2)