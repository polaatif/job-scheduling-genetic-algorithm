from typing import List, Dict
from models import Job, Resource

class JobFragment:
    def __init__(self, job_name, machine_idx, start, end):
        self.job_name = job_name
        self.machine_idx = machine_idx
        self.start = start
        self.end = end

class GreedySplitterScheduler:
    def __init__(self, jobs: List[Job], resources: List[Resource]):
        self.jobs = jobs
        self.resources = resources

    def schedule(self) -> List[JobFragment]:
        # Track remaining work for each job
        job_remaining = {job.name: job.processing_time for job in self.jobs}
        job_priority = {job.name: job.priority for job in self.jobs}
        num_machines = len(self.resources)
        time = 0
        fragments = []
        # Sort jobs by priority (1 is highest)
        jobs_sorted = sorted(self.jobs, key=lambda j: j.priority)
        while any(job_remaining[job.name] > 0 for job in jobs_sorted):
            # For each machine, assign the next available job (by priority, then by remaining work)
            available_jobs = [job for job in jobs_sorted if job_remaining[job.name] > 0]
            for m in range(num_machines):
                if not available_jobs:
                    break
                job = available_jobs[0]  # Pick highest priority unfinished job
                fragments.append(JobFragment(job.name, m, time, time+1))
                job_remaining[job.name] -= 1
                if job_remaining[job.name] == 0:
                    available_jobs.pop(0)
            time += 1
        return fragments 