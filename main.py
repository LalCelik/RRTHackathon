import random
import math
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

def rand_pt(d):
    x = random.uniform(*d[0])
    y = random.uniform(*d[1])
    q_rand = (x,y)
    return q_rand

def rrt_solve(d, q_init:tuple, q_goal:tuple, step, k, circles, radius):
    G = [q_init] #the rrt
    parents = {q_init:None}
    cost = {q_init:0}


    # circles = [(20,30,5), (40,50,5), (80,80,5)]
    # circles = [(20,30), (40,50), (80,80)]

    for i in range(k * 100): #cap on tries so it can't run forever
        if len(G) >= k:
            break

        # New random point on graph
        q_rand = rand_pt(d)

        #find closest vertex
        q_near = find_nearest(q_rand,G)
        q_new = find_new(q_near, q_rand, step)

        #check for collision
        if(check_collide(q_near,q_new,circles)):
            #choose the parent that gives q_new the shortest route from the start
            best, best_cost = best_parent(q_new, [q_near] + find_near(q_new, G, radius), cost, circles)

            parents[q_new] = best #tree
            cost[q_new] = best_cost #total distance from start
            G.append(q_new)

    print("goal reached:", connect_goal(G, parents, cost, q_goal, step, circles))
    return G, parents

def check_collide(q_near, q_new, circles):
    #returns True if the segment q_near -> q_new is clear of every circle
    dx = q_new[0] - q_near[0]
    dy = q_new[1] - q_near[1]
    len_sq = dx*dx + dy*dy
    if len_sq == 0:
        return False #q_new is the same point as q_near

    for x, y, r in circles:
        #closest point on the segment to the circle center (t clamped to 0..1)
        #vector from q_near to the circle center
        to_center_x = x - q_near[0]
        to_center_y = y - q_near[1]

        #how far along the segment the center lines up (0 = q_near, 1 = q_new)
        dot = to_center_x * dx + to_center_y * dy
        t = dot / len_sq
        t = max(0, min(1, t)) #stay on the segment

        #walk t of the way from q_near to q_new
        closest_x = q_near[0] + t * dx
        closest_y = q_near[1] + t * dy
        closest = (closest_x, closest_y)
        if math.dist(closest, (x, y)) <= r:
            return False
    return True

def goal_reached(q_new, q_goal, step):
    return math.dist(q_new, q_goal) <= step

def best_parent(q, points, cost, circles):
    #the point that gives q the shortest route from the start
    best = None
    best_cost = math.inf
    for pt in points:
        new_cost = cost[pt] + math.dist(pt, q)
        if new_cost < best_cost and check_collide(pt, q, circles):
            best = pt
            best_cost = new_cost
    return best, best_cost

def connect_goal(G, parents, cost, q_goal, step, circles):
    #connect the goal to the cheapest tree point that can reach it, False if none can
    best, best_cost = best_parent(q_goal, find_near(q_goal, G, step), cost, circles)
    if best is None:
        return False
    parents[q_goal] = best
    cost[q_goal] = best_cost
    G.append(q_goal)
    return True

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

def find_near(q_new, G, radius):
    #every point in the tree in radius of q_new
    near = []
    for pt in G:
        if math.dist(q_new, pt) <= radius:
            near.append(pt)
    return near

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
            
def get_path(parents, q_goal):
    #follow parents back from the goal to the start, empty if the goal wasn't reached
    path = []
    pt = q_goal if q_goal in parents else None
    while pt is not None:
        path.append(pt)
        pt = parents[pt]
    return path[::-1] #flip it so it goes start -> goal

def display(pt_list, parents, d, circles, q_goal):
    lines = []

    fig, ax = plt.subplots()
    # ax.plot(pt_list)

    ax.scatter(*zip(*pt_list), color='#1F2A44', s=2)

    for pt in pt_list:
        pt_near = parents.get(pt)
        if(pt and pt_near is not None):
            lines.append([pt, pt_near])

    line_collection =  LineCollection(lines, colors='#2F6DB5', linewidths=1)
    ax.add_collection(line_collection)

    for circle in circles: 
        ax.add_patch(plt.Circle(circle[:2], circle[2], color='#800020', fill=True))

    path = get_path(parents, q_goal)
    if path:
        ax.plot(*zip(*path), color='#4A0E8F', linewidth=3, zorder=3) #final path

    ax.scatter(*q_goal, color='#0B6E3B', s=40, zorder=4) #goal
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
        if math.dist((x,y), q_init) > r and math.dist((x,y), q_goal) > r: #don't cover the start or goal
            circles.append((x,y,r))

    print(circles)
    return circles

if  __name__ == "__main__":
    #the first implent
    d = [(0,100), (0,100)] #dimensions
    q_init = rand_pt(d)
    q_goal = rand_pt(d)
    step = 2
    k = 600 #num verticies
    radius = 6 #how far to look for a better parent

    circles = make_circles()
    #circles (x, y, radius)
    #list_circles = [(20,30,5), (40,50,5), (80,80,5)]
    g, parents = rrt_solve(d, q_init, q_goal, step, k, circles, radius)
    display(g, parents, d, circles, q_goal)

    #find closest point of the circle to collision vertex