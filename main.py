from models import Job, Resource, Schedule
from backtracking_scheduler import BacktrackingScheduler
from genetic_scheduler import GeneticScheduler
import time

def get_user_input():
    """Get user input for job scheduling problem."""
    print("\n=== Job Scheduling Problem Setup ===\n")
    
    # Get number of machines (resources)
    while True:
        try:
            num_machines = int(input("Enter the number of machines/resources: "))
            if num_machines > 0:
                break
            print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")

    # Create resources
    resources = []
    for i in range(num_machines):
        while True:
            try:
                print(f"\nMachine {i+1} Setup:")
                name = input(f"Enter name for machine {i+1} (e.g., Machine1): ")
                capacity = int(input(f"Enter capacity for {name}: "))
                if capacity > 0:
                    resources.append(Resource(name, capacity))
                    break
                print("Please enter a positive capacity.")
            except ValueError:
                print("Please enter a valid capacity number.")

    # Get number of jobs
    while True:
        try:
            num_jobs = int(input("\nEnter the number of jobs: "))
            if num_jobs > 0:
                break
            print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")

    # Create jobs
    jobs = []
    for i in range(num_jobs):
        while True:
            try:
                print(f"\nJob {i+1} Setup:")
                name = input(f"Enter name for job {i+1} (e.g., Job1): ")
                processing_time = int(input(f"Enter processing time for {name}: "))
                priority = int(input(f"Enter priority for {name} (1-10, 10 being highest): "))
                
                if processing_time <= 0 or priority < 1 or priority > 10:
                    print("Please enter valid values (processing time > 0, priority 1-10)")
                    continue

                # Get resource requirements
                required_resources = {}
                print("\nResource requirements:")
                for resource in resources:
                    while True:
                        try:
                            req = int(input(f"Enter required capacity for {resource.name} (0 if not needed): "))
                            if 0 <= req <= resource.capacity:
                                if req > 0:  # Only add if resource is actually needed
                                    required_resources[resource.id] = req
                                break
                            print(f"Please enter a value between 0 and {resource.capacity}")
                        except ValueError:
                            print("Please enter a valid number.")

                # Get dependencies
                dependencies = []
                if i > 0:  # Only ask for dependencies if there are previous jobs
                    print("\nDependencies:")
                    print("Available jobs:", ", ".join(j.name for j in jobs))
                    deps = input("Enter dependent job names (comma-separated, or press Enter if none): ").strip()
                    if deps:
                        dep_names = [name.strip() for name in deps.split(",")]
                        for dep_name in dep_names:
                            dep_job = next((j for j in jobs if j.name == dep_name), None)
                            if dep_job:
                                dependencies.append(dep_job.id)

                jobs.append(Job(name, processing_time, priority, required_resources, dependencies))
                break
            except ValueError:
                print("Please enter valid values.")

    return jobs, resources

def print_schedule(schedule: Schedule):
    """Print the schedule in a readable format."""
    print("\nSchedule:")
    print("=" * 50)
    print(f"Makespan: {schedule.get_makespan()}")
    print("\nJob Schedule:")
    for job in sorted(schedule.jobs, key=lambda x: x.start_time or 0):
        print(f"{job.name} (Priority: {job.priority}): Start={job.start_time}, End={job.end_time}")
    print("=" * 50)

def main():
    # Get user input for the problem
    print("Welcome to the Job Scheduling Problem Solver!")
    jobs, resources = get_user_input()

    # Solve using Backtracking
    print("\nSolving with Backtracking Search Algorithm...")
    start_time = time.time()
    backtrack_scheduler = BacktrackingScheduler(jobs, resources)
    backtrack_schedule = backtrack_scheduler.schedule()
    backtrack_time = time.time() - start_time

    if backtrack_schedule:
        print(f"\nBacktracking solution found in {backtrack_time:.2f} seconds")
        print_schedule(backtrack_schedule)
    else:
        print("No valid schedule found using Backtracking")

    # Solve using Genetic Algorithm
    print("\nSolving with Genetic Algorithm...")
    start_time = time.time()
    genetic_scheduler = GeneticScheduler(jobs, resources)
    genetic_schedule = genetic_scheduler.schedule()
    genetic_time = time.time() - start_time

    if genetic_schedule:
        print(f"\nGenetic Algorithm solution found in {genetic_time:.2f} seconds")
        print_schedule(genetic_schedule)
    else:
        print("No valid schedule found using Genetic Algorithm")

if __name__ == "__main__":
    main() 