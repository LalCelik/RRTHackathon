# RRT Path Planner

A 2D path planner that finds a route from a random start to a random goal around circular obstacles. It is built from scratch in Python on a Rapidly-Exploring Random Tree (RRT), and uses the parent selection step from RRT* to keep paths short.

<p align="center">
  <img src="rrt.gif" alt="RRT growing around circular obstacles until it connects the start to the goal" width="600">
</p>

The tree is blue, the obstacles are dark red, the goal is green and the final path is purple.

## Overview

- **World:** A 100 x 100 area with a random start, a random goal and up to 100 random circles, with radii from 0 to 10. Circles that would cover the start or goal are skipped.
- **Tree growth:** Each iteration samples a random point, finds the nearest vertex in the tree and takes a fixed-size step toward the sample.
- **Collision checking:** The closest point on the new segment to each circle's center is found by projecting the center onto the segment. If that point is within the circle's radius, the step is rejected.
- **Parent selection (from RRT\*):** A new vertex connects to the nearby vertex that gives it the shortest collision-free route from the start, not just the closest one. Existing vertices are not rewired, so this is not full RRT*.
- **Path:** Once the tree is built, the goal connects to the cheapest vertex within one step of it, and the path is traced back through the parents.

## Files

| File | Description |
| --- | --- |
| `main.py` | Planner, collision checking, obstacle generation and plotting |
| `rrt.gif` | Animation of an example run |

## How to Run

```bash
pip install matplotlib
python3 main.py
```

This opens a plot of the finished tree and prints whether the goal was reached. Every run is random, and some don't reach the goal because obstacles block the way or the tree runs out of vertices first.

The settings are at the bottom of `main.py`:

| Variable | Default | Description |
| --- | --- | --- |
| `step` | 2 | Length of each new branch |
| `k` | 600 | Maximum number of vertices grown |
| `radius` | 6 | How far to look for a better parent |

## Tools

Python, Matplotlib

## Reference

[RRT algorithm and math, Robot Proving Grounds](https://existentialrobotics.org/RobotProvingGrounds/algorithms/planning/content/rrt/README.md)
