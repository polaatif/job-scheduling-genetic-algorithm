from models import Job, Resource, Schedule
from backtracking_scheduler import BacktrackingScheduler
from genetic_scheduler import GeneticScheduler
import time

def run_test_case(name, num_machines, jobs_data, algorithm="both"):
    print(f"\n{'='*50}")
    print(f"Running Test Case: {name}")
    print(f"{'='*50}")
    
    # Create resources
    resources = [Resource(f"Machine{i}", 4) for i in range(num_machines)]
    
    # Create jobs
    jobs = []
    for job_data in jobs_data:
        name, proc_time, priority = job_data
        jobs.append(Job(name, proc_time, priority, {}))
    
    results = {}
    
    if algorithm in ["backtracking", "both"]:
        # Run Backtracking
        print("\nRunning Backtracking Algorithm...")
        start_time = time.time()
        backtrack_scheduler = BacktrackingScheduler(jobs.copy(), resources.copy())
        backtrack_schedule = backtrack_scheduler.schedule()
        backtrack_time = time.time() - start_time
        
        if backtrack_schedule:
            results["backtracking"] = {
                "time": backtrack_time,
                "makespan": backtrack_schedule.get_makespan()
            }
            print(f"Backtracking completed in {backtrack_time:.2f} seconds")
            print(f"Makespan: {backtrack_schedule.get_makespan()}")
            print("\nJob Schedule:")
            for job in sorted(backtrack_schedule.jobs, key=lambda x: x.start_time or 0):
                print(f"{job.name} (Priority: {job.priority}): Start={job.start_time}, End={job.end_time}")
        else:
            print("Backtracking failed to find valid schedule")
    
    if algorithm in ["genetic", "both"]:
        # Run Genetic
        print("\nRunning Genetic Algorithm...")
        start_time = time.time()
        genetic_scheduler = GeneticScheduler(jobs.copy(), resources.copy())
        genetic_schedule = genetic_scheduler.schedule()
        genetic_time = time.time() - start_time
        
        if genetic_schedule:
            results["genetic"] = {
                "time": genetic_time,
                "makespan": genetic_schedule.get_makespan()
            }
            print(f"Genetic completed in {genetic_time:.2f} seconds")
            print(f"Makespan: {genetic_schedule.get_makespan()}")
            print("\nJob Schedule:")
            for job in sorted(genetic_schedule.jobs, key=lambda x: x.start_time or 0):
                print(f"{job.name} (Priority: {job.priority}): Start={job.start_time}, End={job.end_time}")
        else:
            print("Genetic algorithm failed to find valid schedule")
    
    return results

def main():
    # Test Case 1: Basic Scheduling
    test1_jobs = [
        ("Job1", 4, 8),
        ("Job2", 3, 7),
        ("Job3", 5, 9),
        ("Job4", 2, 6),
        ("Job5", 4, 8)
    ]
    test1_results = run_test_case("Basic Scheduling", 3, test1_jobs)
    
    # Test Case 2: High Load
    test2_jobs = [
        ("Task1", 3, 9),
        ("Task2", 2, 8),
        ("Task3", 4, 7),
        ("Task4", 3, 9),
        ("Task5", 2, 6),
        ("Task6", 5, 8),
        ("Task7", 3, 7),
        ("Task8", 4, 6)
    ]
    test2_results = run_test_case("High Load", 2, test2_jobs)
    
    # Test Case 3: Quick Jobs
    test3_jobs = [
        ("Quick1", 1, 5),
        ("Quick2", 2, 6),
        ("Quick3", 1, 7),
        ("Quick4", 2, 8),
        ("Quick5", 1, 5),
        ("Quick6", 2, 6)
    ]
    test3_results = run_test_case("Quick Jobs", 4, test3_jobs)
    
    # Test Case 4: Long Jobs
    test4_jobs = [
        ("Long1", 8, 9),
        ("Long2", 7, 8),
        ("Long3", 9, 7),
        ("Long4", 6, 9)
    ]
    test4_results = run_test_case("Long Jobs", 3, test4_jobs)
    
    # Test Case 5: Mixed Durations
    test5_jobs = [
        ("Mix1", 2, 10),
        ("Mix2", 6, 9),
        ("Mix3", 3, 8),
        ("Mix4", 5, 7),
        ("Mix5", 1, 10),
        ("Mix6", 4, 8),
        ("Mix7", 2, 9),
        ("Mix8", 3, 7),
        ("Mix9", 5, 6),
        ("Mix10", 4, 8)
    ]
    test5_results = run_test_case("Mixed Durations", 5, test5_jobs)
    
    # Print Summary
    print("\n" + "="*50)
    print("Test Results Summary")
    print("="*50)
    
    all_results = {
        "Basic Scheduling": test1_results,
        "High Load": test2_results,
        "Quick Jobs": test3_results,
        "Long Jobs": test4_results,
        "Mixed Durations": test5_results
    }
    
    for test_name, results in all_results.items():
        print(f"\n{test_name}:")
        if "backtracking" in results:
            print(f"  Backtracking: {results['backtracking']['time']:.2f}s, "
                  f"Makespan: {results['backtracking']['makespan']}")
        if "genetic" in results:
            print(f"  Genetic: {results['genetic']['time']:.2f}s, "
                  f"Makespan: {results['genetic']['makespan']}")

if __name__ == "__main__":
    main() 