# Job Scheduling Problem Solver: Genetic Algorithm vs Backtracking

This project implements and compares search and optimization approaches to solve the Job Scheduling Problem (JSP):
1. Backtracking Search Algorithm
2. Genetic Algorithm

## Problem Description

The Job Scheduling Problem involves efficiently assigning a set of jobs to available resources while respecting constraints and optimizing objectives. Each job has:
- Processing time
- Resource requirements
- Dependencies on other jobs

The goal is to find an optimal schedule that minimizes the makespan (total completion time) while satisfying all constraints.

## Features

- **Backtracking Search Algorithm**
  - Systematic exploration of the solution space
  - Guarantees finding optimal solution (if exists)
  - May be slow for large problem instances

- **Genetic Algorithm**
  - Population-based evolutionary approach
  - Can find good solutions quickly
  - No guarantee of optimality
  - Configurable parameters (population size, generations, mutation rate)

- **Constraint Handling**
  - Resource capacity constraints
  - Job dependency constraints
  - Temporal constraints

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the main script to see both algorithms in action on a sample problem:

```bash
python main.py
```

### Creating Custom Problems

You can create custom scheduling problems by modifying the `create_sample_problem()` function in `main.py`. Define your own:
- Resources with capacities
- Jobs with processing times
- Resource requirements
- Job dependencies

## Project Structure

- `models.py`: Core data structures (Job, Resource, Schedule)
- `backtracking_scheduler.py`: Backtracking Search Algorithm implementation
- `genetic_scheduler.py`: Genetic Algorithm implementation
- `main.py`: Example usage and sample problem
- `requirements.txt`: Project dependencies

## Algorithm Details

### Backtracking Search
- Systematically explores possible job assignments
- Backtracks when constraints are violated
- Maintains best solution found so far
- Complete but may be slow for large problems

### Genetic Algorithm
- Maintains population of potential schedules
- Uses tournament selection for parent selection
- Implements order-based crossover
- Includes mutation operator for diversity
- Elitism to preserve best solutions
- Fast but may not find optimal solution

## Performance Considerations

- Backtracking is preferred for small to medium problems where optimality is required
- Genetic Algorithm is better for large problems where good solutions are needed quickly
- Both algorithms respect all problem constraints
- Memory usage scales with problem size

## Contributing

Contributions are welcome! Please feel free to submit pull requests. 

## Also included

- `greedy_splitter_scheduler.py`: a greedy heuristic that splits jobs across machines by priority, used as a fast baseline.
- `gui.py`: Tkinter + Matplotlib interface that draws each schedule as a Gantt chart.
- `run_tests.py` / `test_cases.md`: test scenarios covering dependencies and resource capacity.

## Tech stack

Python · Genetic Algorithms · Backtracking / Constraint Satisfaction · Tkinter · Matplotlib · NumPy

---
Artificial Intelligence course project, Helwan National University. Author: **Pola Atif**.
