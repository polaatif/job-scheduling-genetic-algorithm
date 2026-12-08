from dataclasses import dataclass
from typing import List, Dict, Optional
import uuid

@dataclass
class Resource:
    id: str
    name: str
    capacity: int
    current_load: int = 0

    def __init__(self, name: str, capacity: int):
        self.id = str(uuid.uuid4())
        self.name = name
        self.capacity = capacity
        self.current_load = 0

    def can_accommodate(self, required_capacity: int) -> bool:
        return self.current_load + required_capacity <= self.capacity

@dataclass
class Job:
    id: str
    name: str
    processing_time: int
    priority: int
    required_resources: Dict[str, int]  # Resource ID -> Required Capacity
    dependencies: List[str]  # List of Job IDs that must complete before this job
    start_time: Optional[int] = None
    end_time: Optional[int] = None

    def __init__(self, name: str, processing_time: int, priority: int, required_resources: Dict[str, int], dependencies: List[str] = None):
        self.id = str(uuid.uuid4())
        self.name = name
        self.processing_time = processing_time
        self.priority = priority
        self.required_resources = required_resources
        self.dependencies = dependencies or []
        self.start_time = None
        self.end_time = None

    def is_scheduled(self) -> bool:
        return self.start_time is not None and self.end_time is not None

@dataclass
class Schedule:
    jobs: List[Job]
    resources: List[Resource]
    makespan: int = 0

    def is_valid(self) -> bool:
        # Check if all jobs are scheduled
        if not all(job.is_scheduled() for job in self.jobs):
            return False

        # Check resource constraints
        resource_usage = {}  # Resource ID -> List of usage over time
        for resource in self.resources:
            resource_usage[resource.id] = [0] * (self.makespan + 1)

        for job in self.jobs:
            # Check dependency constraints
            for dep_id in job.dependencies:
                dep_job = next((j for j in self.jobs if j.id == dep_id), None)
                if dep_job is None or not dep_job.is_scheduled() or dep_job.end_time > job.start_time:
                    return False

            # Check resource constraints
            for resource_id, required_capacity in job.required_resources.items():
                resource = next((r for r in self.resources if r.id == resource_id), None)
                if resource is None:
                    return False
                
                for t in range(job.start_time, job.end_time):
                    resource_usage[resource_id][t] += required_capacity
                    if resource_usage[resource_id][t] > resource.capacity:
                        return False

        return True

    def get_makespan(self) -> int:
        if not self.jobs:
            return 0
        return max(job.end_time for job in self.jobs if job.is_scheduled()) 