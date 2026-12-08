import random
from typing import List, Tuple, Optional
from copy import deepcopy
import numpy as np
from models import Job, Resource, Schedule

class GeneticScheduler:
    def __init__(self, jobs: List[Job], resources: List[Resource],
                 population_size: int = 100,
                 generations: int = 50,
                 mutation_rate: float = 0.1,
                 elite_size: int = 10):
        self.jobs = jobs
        self.resources = resources
        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.elite_size = elite_size
        self.best_schedule: Optional[Schedule] = None

    def schedule(self) -> Optional[Schedule]:
        """Main entry point for the genetic scheduler."""
        # Initialize population
        population = self._initialize_population()
        
        for generation in range(self.generations):
            # Evaluate fitness for all schedules
            fitness_scores = [self._calculate_fitness(schedule) for schedule in population]
            
            # Store best schedule
            best_idx = np.argmax(fitness_scores)
            if self.best_schedule is None or fitness_scores[best_idx] > self._calculate_fitness(self.best_schedule):
                self.best_schedule = deepcopy(population[best_idx])

            # Select parents for next generation
            parents = self._select_parents(population, fitness_scores)
            
            # Create next generation
            next_generation = []
            
            # Add elite schedules
            sorted_indices = np.argsort(fitness_scores)[::-1]
            for i in range(self.elite_size):
                next_generation.append(deepcopy(population[sorted_indices[i]]))
            
            # Create offspring through crossover and mutation
            while len(next_generation) < self.population_size:
                parent1, parent2 = random.sample(parents, 2)
                child = self._crossover(parent1, parent2)
                if random.random() < self.mutation_rate:
                    child = self._mutate(child)
                next_generation.append(child)
            
            population = next_generation

        return self.best_schedule

    def _initialize_population(self) -> List[Schedule]:
        """Create initial population of random schedules."""
        population = []
        for _ in range(self.population_size):
            schedule = Schedule(deepcopy(self.jobs), deepcopy(self.resources))
            job_order = list(range(len(self.jobs)))
            random.shuffle(job_order)
            
            current_time = 0
            for job_idx in job_order:
                job = schedule.jobs[job_idx]
                # Find earliest possible time to schedule job
                while not self._can_schedule_job_at_time(job, schedule, current_time):
                    current_time += 1
                
                job.start_time = current_time
                job.end_time = current_time + job.processing_time
                
            population.append(schedule)
        
        return population

    def _calculate_fitness(self, schedule: Schedule) -> float:
        """Calculate fitness score for a schedule."""
        if not schedule.is_valid():
            return 0.0
        
        makespan = schedule.get_makespan()
        if makespan == 0:
            return 0.0
        
        # Calculate priority-weighted completion time
        priority_score = 0
        max_priority = 10  # Since we defined priority range as 1-10
        
        for job in schedule.jobs:
            if job.is_scheduled():
                # Higher priority jobs should finish earlier
                # Normalize completion time to 0-1 range and invert it
                normalized_completion = 1 - (job.end_time / makespan)
                # Weight by priority (normalized to 0-1 range)
                priority_weight = job.priority / max_priority
                priority_score += normalized_completion * priority_weight
        
        # Combine makespan and priority scores
        # We want to minimize makespan and maximize priority score
        makespan_score = 1.0 / makespan
        return makespan_score * (1 + priority_score)

    def _select_parents(self, population: List[Schedule], fitness_scores: List[float]) -> List[Schedule]:
        """Select parents using tournament selection."""
        tournament_size = 5
        parents = []
        
        while len(parents) < self.population_size:
            tournament_indices = random.sample(range(len(population)), tournament_size)
            tournament_fitness = [fitness_scores[i] for i in tournament_indices]
            winner_idx = tournament_indices[np.argmax(tournament_fitness)]
            parents.append(population[winner_idx])
        
        return parents

    def _crossover(self, parent1: Schedule, parent2: Schedule) -> Schedule:
        """Create child schedule through crossover of parents."""
        child = Schedule(deepcopy(self.jobs), deepcopy(self.resources))
        
        # Create job order based on start times from both parents
        p1_order = sorted(range(len(parent1.jobs)), 
                         key=lambda i: parent1.jobs[i].start_time if parent1.jobs[i].start_time is not None else float('inf'))
        p2_order = sorted(range(len(parent2.jobs)), 
                         key=lambda i: parent2.jobs[i].start_time if parent2.jobs[i].start_time is not None else float('inf'))
        
        # Crossover point
        crossover_point = random.randint(0, len(self.jobs))
        
        # Combine orders
        job_order = p1_order[:crossover_point] + [x for x in p2_order if x not in p1_order[:crossover_point]]
        
        # Schedule jobs in the combined order
        current_time = 0
        for job_idx in job_order:
            job = child.jobs[job_idx]
            while not self._can_schedule_job_at_time(job, child, current_time):
                current_time += 1
            
            job.start_time = current_time
            job.end_time = current_time + job.processing_time
        
        return child

    def _mutate(self, schedule: Schedule) -> Schedule:
        """Mutate schedule by randomly rescheduling some jobs."""
        # Select random job to reschedule
        job_idx = random.randint(0, len(schedule.jobs) - 1)
        job = schedule.jobs[job_idx]
        
        # Remove job from schedule
        old_start = job.start_time
        old_end = job.end_time
        job.start_time = None
        job.end_time = None
        
        # Try to reschedule job at a different time
        current_time = random.randint(0, old_start + old_end)
        max_attempts = 100
        attempts = 0
        
        while attempts < max_attempts:
            if self._can_schedule_job_at_time(job, schedule, current_time):
                job.start_time = current_time
                job.end_time = current_time + job.processing_time
                break
            current_time = (current_time + 1) % (old_start + old_end + 10)
            attempts += 1
        
        # If couldn't find new valid time, restore old schedule
        if job.start_time is None:
            job.start_time = old_start
            job.end_time = old_end
        
        return schedule

    def _can_schedule_job_at_time(self, job: Job, schedule: Schedule, start_time: int) -> bool:
        """Check if job can be scheduled at given time."""
        # Check dependencies
        for dep_id in job.dependencies:
            dep_job = next((j for j in schedule.jobs if j.id == dep_id), None)
            if dep_job is None or not dep_job.is_scheduled() or dep_job.end_time > start_time:
                return False

        # Check resource constraints
        for resource_id, required_capacity in job.required_resources.items():
            resource = next((r for r in schedule.resources if r.id == resource_id), None)
            if resource is None:
                return False
            
            # Check resource availability during job duration
            for t in range(start_time, start_time + job.processing_time):
                current_usage = sum(
                    j.required_resources.get(resource_id, 0)
                    for j in schedule.jobs
                    if j.is_scheduled() and j.start_time <= t < j.end_time
                )
                if current_usage + required_capacity > resource.capacity:
                    return False
        
        return True 