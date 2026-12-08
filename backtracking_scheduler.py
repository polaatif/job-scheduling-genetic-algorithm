from typing import List, Optional, Dict
from copy import deepcopy
from models import Job, Resource, Schedule

class BacktrackingScheduler:
    def __init__(self, jobs: List[Job], resources: List[Resource]):
        self.jobs = jobs
        self.resources = resources
        self.best_schedule: Optional[Schedule] = None
        self.best_makespan = float('inf')

    def schedule(self) -> Optional[Schedule]:
        """Main entry point for the backtracking scheduler."""
        initial_schedule = Schedule(deepcopy(self.jobs), deepcopy(self.resources))
        self._backtrack(initial_schedule, 0)
        return self.best_schedule

    def _get_available_jobs(self, schedule: Schedule, current_time: int) -> List[Job]:
        """Get list of jobs that can be scheduled at the current time."""
        available_jobs = []
        for job in schedule.jobs:
            if job.is_scheduled():
                continue

            # Check if all dependencies are completed
            dependencies_met = True
            for dep_id in job.dependencies:
                dep_job = next((j for j in schedule.jobs if j.id == dep_id), None)
                if dep_job is None or not dep_job.is_scheduled() or dep_job.end_time > current_time:
                    dependencies_met = False
                    break

            if not dependencies_met:
                continue

            # Check if required resources are available
            resources_available = True
            for resource_id, required_capacity in job.required_resources.items():
                resource = next((r for r in schedule.resources if r.id == resource_id), None)
                if resource is None or not resource.can_accommodate(required_capacity):
                    resources_available = False
                    break

            if resources_available:
                available_jobs.append(job)

        return available_jobs

    def _update_resource_usage(self, schedule: Schedule, job: Job, start_time: int, is_adding: bool):
        """Update resource usage when adding or removing a job."""
        multiplier = 1 if is_adding else -1
        for resource_id, required_capacity in job.required_resources.items():
            resource = next(r for r in schedule.resources if r.id == resource_id)
            resource.current_load += required_capacity * multiplier

    def _backtrack(self, schedule: Schedule, current_time: int):
        """Recursive backtracking function to find optimal schedule."""
        available_jobs = self._get_available_jobs(schedule, current_time)

        if not available_jobs:
            # Check if all jobs are scheduled
            if all(job.is_scheduled() for job in schedule.jobs):
                makespan = schedule.get_makespan()
                if makespan < self.best_makespan:
                    self.best_makespan = makespan
                    self.best_schedule = deepcopy(schedule)
            return

        for job in available_jobs:
            # Try scheduling the job at current_time
            job.start_time = current_time
            job.end_time = current_time + job.processing_time
            
            # Update resource usage
            self._update_resource_usage(schedule, job, current_time, True)

            # If schedule is still valid, continue with next time slot
            if schedule.is_valid():
                next_time = min(
                    (j.end_time for j in schedule.jobs if j.is_scheduled()),
                    default=current_time + 1
                )
                self._backtrack(schedule, next_time)

            # Backtrack: undo the scheduling
            self._update_resource_usage(schedule, job, current_time, False)
            job.start_time = None
            job.end_time = None 