# Autonomous Robot Navigation System

Using A*, BFS, DFS, and Uniform Cost Search

## Project Overview

This project demonstrates an AI-based robot navigation system that finds a path from a start point to a goal point inside a grid environment.

The environment contains blocked cells that act as obstacles, so the robot cannot move in a straight line all the time. Instead, it must search for a valid route around those obstacles.

The project supports probability-based obstacle generation during simulation. Each time the user runs the simulation, a new obstacle layout is created and the selected algorithm is tested on that new map.

The project compares multiple pathfinding algorithms on the same map:

- A*
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Uniform Cost Search (UCS)

To make the project easier to present and review, it now includes:

- a Python backend that runs the navigation logic
- a one-page frontend that visualizes the grid and algorithm results

## Objective

The goal of this project is to build a navigation system that can:

- move a robot from the start position to the goal position
- avoid blocked cells in the grid
- compare how different search algorithms behave
- generate new obstacle layouts during simulation
- show the robot path and live step count in a clear visual format

## How The System Works

The system uses a 10x10 grid.

- `0` represents a free cell
- `1` represents an obstacle

The robot starts at `(0, 0)` and the goal is `(9, 9)`.

When the page loads, the frontend can show the default navigation data.

When the user clicks `Simulate`:

- a new obstacle map is generated in the backend
- each non-start and non-goal cell gets an obstacle with probability `0.2`
- the backend runs A*, BFS, DFS, and Uniform Cost Search on that map
- the selected algorithm is animated on the frontend
- the step counter updates live while the robot moves

Each algorithm checks the available neighboring cells and tries to reach the goal without crossing any obstacle.

The backend computes the paths, and the frontend displays:

- the map layout
- the blocked cells
- the selected algorithm
- the route found by that algorithm
- the live step count during simulation
- the traced route while the robot moves

## Core Techniques Used

### 1. A* Search

A* is used to find a short path by combining:

- the distance already travelled
- an estimate of how far the goal is

In this project, the estimate is based on Manhattan distance.

### 2. Breadth-First Search

BFS explores the grid level by level. It is useful for finding a shortest path in an unweighted grid.

### 3. Depth-First Search

DFS explores one route deeply before backtracking. It can reach the goal, but the path is not always the shortest.

### 4. Uniform Cost Search

Uniform Cost Search expands paths based on total path cost. Since each move in this grid has the same cost, its result is comparable to shortest-path behavior.

### 5. Probability-Based Obstacle Generation

The simulation uses a simple probability rule for obstacle placement.

- obstacle probability per cell: `0.2`
- start and goal cells are always kept open
- a new map is generated every time `Simulate` is clicked

This makes the simulation less repetitive and helps compare how the algorithms respond to changing obstacle locations.

## Current Environment

- Grid size: `10 x 10`
- Start: `(0, 0)`
- Goal: `(9, 9)`
- Obstacles: generated probabilistically during simulation
- Obstacle probability: `0.2`
- Movement allowed: up, down, left, right

## Frontend And Backend

### Backend

The backend is written in Python and contains the pathfinding logic and obstacle generation.

- `backend/index.py` handles grid creation, probability-based obstacle generation, and algorithm execution
- `backend/server.py` exposes the results through a simple JSON API

### Frontend

The frontend is a single-page website built in one HTML file with Tailwind CSS loaded from CDN.

It presents the project like a robotics control interface and helps visualize the output of each algorithm more clearly.

## Project Structure

```text
AI_Project/
├── backend/
│   ├── index.py
│   └── server.py
├── frontend/
│   ├── index.html
│   ├── dist/
│   ├── node_modules/
│   ├── package-lock.json
│   ├── package.json
│   └── src/
└── README.md
```

## API Endpoints

- `GET /api/results` returns grid data, obstacles, start and goal positions, and path results for all algorithms
- `GET /api/simulate?obstacle_probability=0.2` returns a new obstacle map and fresh algorithm results for simulation
- `GET /api/health` returns a simple backend status response

## Technologies Used

- Python
- HTML
- Tailwind CSS
- JavaScript
- Probability-based obstacle generation using Python `random`
- `collections.deque`
- `heapq`
- `random`
- Python `http.server`

## Run Locally

### 1. Start the backend

```bash
python3 backend/server.py
```

The backend runs at `http://127.0.0.1:8000`.

### 2. Serve the frontend

```bash
python3 -m http.server 5500 --directory frontend
```

Then open `http://127.0.0.1:5500` in the browser.

## Simulation Flow

1. Start the backend server.
2. Serve the frontend directory.
3. Open the page in the browser.
4. Select one of the algorithms.
5. Click `Simulate`.
6. A new obstacle layout is generated with probability `0.2`.
7. The selected algorithm is animated on the grid with a live step counter.
