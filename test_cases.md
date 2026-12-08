# Job Scheduler Test Cases

## Test Case 1: Basic Scheduling (3 Machines, 5 Jobs)
```
Number of Machines: 3
Number of Jobs: 5

Jobs:
1. Name: Job1    Time: 4    Priority: 8
2. Name: Job2    Time: 3    Priority: 7
3. Name: Job3    Time: 5    Priority: 9
4. Name: Job4    Time: 2    Priority: 6
5. Name: Job5    Time: 4    Priority: 8
```
Expected Result:
- Job3 (highest priority) should start first
- Jobs with equal priority (Job1 and Job5) should be distributed across different machines
- Total completion time should be minimized

## Test Case 2: High Load (2 Machines, 8 Jobs)
```
Number of Machines: 2
Number of Jobs: 8

Jobs:
1. Name: Task1    Time: 3    Priority: 9
2. Name: Task2    Time: 2    Priority: 8
3. Name: Task3    Time: 4    Priority: 7
4. Name: Task4    Time: 3    Priority: 9
5. Name: Task5    Time: 2    Priority: 6
6. Name: Task6    Time: 5    Priority: 8
7. Name: Task7    Time: 3    Priority: 7
8. Name: Task8    Time: 4    Priority: 6
```
Expected Result:
- Tasks with priority 9 (Task1, Task4) should be scheduled first
- Load should be balanced between the two machines
- Lower priority jobs might be delayed

## Test Case 3: Quick Jobs (4 Machines, 6 Jobs)
```
Number of Machines: 4
Number of Jobs: 6

Jobs:
1. Name: Quick1    Time: 1    Priority: 5
2. Name: Quick2    Time: 2    Priority: 6
3. Name: Quick3    Time: 1    Priority: 7
4. Name: Quick4    Time: 2    Priority: 8
5. Name: Quick5    Time: 1    Priority: 5
6. Name: Quick6    Time: 2    Priority: 6
```
Expected Result:
- Quick4 (priority 8) should start immediately
- Short jobs should be well-distributed
- Some machines might have idle time
- Total makespan should be relatively short

## Test Case 4: Long Jobs (3 Machines, 4 Jobs)
```
Number of Machines: 3
Number of Jobs: 4

Jobs:
1. Name: Long1    Time: 8    Priority: 9
2. Name: Long2    Time: 7    Priority: 8
3. Name: Long3    Time: 9    Priority: 7
4. Name: Long4    Time: 6    Priority: 9
```
Expected Result:
- Long1 and Long4 (priority 9) should start first on different machines
- Long processing times should be balanced across machines
- Clear visualization of extended timelines

## Test Case 5: Mixed Durations (5 Machines, 10 Jobs)
```
Number of Machines: 5
Number of Jobs: 10

Jobs:
1. Name: Mix1     Time: 2    Priority: 10
2. Name: Mix2     Time: 6    Priority: 9
3. Name: Mix3     Time: 3    Priority: 8
4. Name: Mix4     Time: 5    Priority: 7
5. Name: Mix5     Time: 1    Priority: 10
6. Name: Mix6     Time: 4    Priority: 8
7. Name: Mix7     Time: 2    Priority: 9
8. Name: Mix8     Time: 3    Priority: 7
9. Name: Mix9     Time: 5    Priority: 6
10. Name: Mix10   Time: 4    Priority: 8
```
Expected Result:
- Mix1 and Mix5 (priority 10) should start first
- Short high-priority jobs should not block long high-priority jobs unnecessarily
- Good distribution across all 5 machines
- Complex scheduling pattern should emerge

## Test Case 6: Stress Test (8 Machines, 15 Jobs)
```
Number of Machines: 8
Number of Jobs: 15

Jobs:
1. Name: Stress1    Time: 3    Priority: 10
2. Name: Stress2    Time: 4    Priority: 9
3. Name: Stress3    Time: 2    Priority: 8
4. Name: Stress4    Time: 5    Priority: 7
5. Name: Stress5    Time: 3    Priority: 10
6. Name: Stress6    Time: 4    Priority: 9
7. Name: Stress7    Time: 2    Priority: 8
8. Name: Stress8    Time: 5    Priority: 7
9. Name: Stress9    Time: 3    Priority: 6
10. Name: Stress10  Time: 4    Priority: 5
11. Name: Stress11  Time: 2    Priority: 10
12. Name: Stress12  Time: 5    Priority: 9
13. Name: Stress13  Time: 3    Priority: 8
14. Name: Stress14  Time: 4    Priority: 7
15. Name: Stress15  Time: 2    Priority: 6
```
Expected Result:
- All priority 10 jobs (Stress1, Stress5, Stress11) should start early
- Good load balancing across 8 machines
- Complex scheduling with many parallel jobs
- Test scheduler's ability to handle larger datasets

## Evaluation Criteria for All Test Cases:

1. Priority Adherence:
   - Higher priority jobs should generally start before lower priority ones
   - Jobs with equal priority should be scheduled efficiently

2. Resource Utilization:
   - Machines should not have unnecessary idle time
   - Load should be reasonably balanced across machines

3. Completion Time:
   - Total makespan should be minimized
   - Individual job completion times should be reasonable

4. Visualization:
   - Gantt chart should be clear and readable
   - Color coding should help distinguish different jobs
   - Time scale should be appropriate for the job durations

## How to Run Tests:

1. Launch the scheduler:
```bash
python gui.py
```

2. For each test case:
   - Enter the specified number of machines and jobs
   - Input the job details as listed
   - Try both Backtracking and Genetic algorithms
   - Compare the results with expected outcomes

3. Compare results between algorithms:
   - Note which algorithm performs better for different scenarios
   - Check if the solutions meet the evaluation criteria
   - Observe any patterns in how jobs are distributed 