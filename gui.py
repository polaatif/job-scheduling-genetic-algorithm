import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from models import Job, Resource, Schedule
from backtracking_scheduler import BacktrackingScheduler
from genetic_scheduler import GeneticScheduler
import random

class SchedulerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Job Scheduler")
        self.root.geometry("1200x800")
        
        # Data storage
        self.jobs = []
        self.job_entries = []
        self.resources = []
        
        # Create main frames
        self.input_frame = ttk.Frame(self.root, padding="10")
        self.input_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.create_setup_section()
        self.create_visualization_frame()
        
        # Style configuration
        self.colors = ['#FF9999', '#66B2FF', '#99FF99', '#FFCC99', '#FF99CC', '#99CCFF']
    
    def create_setup_section(self):
        # Setup frame for initial inputs
        setup_frame = ttk.Frame(self.input_frame)
        setup_frame.grid(row=0, column=0, pady=10, sticky=(tk.W, tk.E))
        
        # Number of machines input
        ttk.Label(setup_frame, text="Number of Machines:").grid(row=0, column=0, padx=5)
        self.num_machines_entry = ttk.Entry(setup_frame, width=10)
        self.num_machines_entry.grid(row=0, column=1, padx=5)
        self.num_machines_entry.insert(0, "3")  # Default value
        
        # Number of jobs input
        ttk.Label(setup_frame, text="Number of Jobs:").grid(row=1, column=0, padx=5, pady=5)
        self.num_jobs_entry = ttk.Entry(setup_frame, width=10)
        self.num_jobs_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Button(setup_frame, text="Create Job Entries", 
                  command=self.create_job_entries).grid(row=1, column=2, padx=5)

        # Jobs section
        self.jobs_frame = ttk.Frame(self.input_frame)
        self.jobs_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # Buttons frame
        self.button_frame = ttk.Frame(self.input_frame)
        self.button_frame.grid(row=2, column=0, pady=20)
        
        ttk.Button(self.button_frame, text="Schedule (Backtracking)", 
                  command=lambda: self.schedule_jobs("backtracking")).grid(row=0, column=0, padx=5)
        ttk.Button(self.button_frame, text="Schedule (Genetic)", 
                  command=lambda: self.schedule_jobs("genetic")).grid(row=0, column=1, padx=5)

    def create_job_entries(self):
        try:
            num_machines = int(self.num_machines_entry.get())
            num_jobs = int(self.num_jobs_entry.get())
            
            if num_machines <= 0 or num_jobs <= 0:
                messagebox.showerror("Error", "Please enter positive numbers")
                return
                
            # Create resources
            self.resources = [
                Resource(f"Machine{i}", 4) for i in range(num_machines)
            ]
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
            return
        
        # Clear existing entries
        for widget in self.jobs_frame.winfo_children():
            widget.destroy()
        self.job_entries.clear()
        
        # Create headers
        headers = ['Job Name', 'Processing Time', 'Priority']
        for i, header in enumerate(headers):
            ttk.Label(self.jobs_frame, text=header).grid(row=0, column=i, padx=5)
        
        # Create entry rows
        for i in range(num_jobs):
            entries = []
            for j in range(len(headers)):
                entry = ttk.Entry(self.jobs_frame)
                entry.grid(row=i+1, column=j, padx=5, pady=2)
                entries.append(entry)
            self.job_entries.append(entries)
    
    def schedule_jobs(self, algorithm):
        self.jobs.clear()
        
        # Collect job data
        for entries in self.job_entries:
            try:
                name = entries[0].get().strip()
                processing_time = int(entries[1].get())
                priority = int(entries[2].get())
                
                if name and processing_time > 0 and 1 <= priority <= 10:
                    # Initially create job without resource assignment
                    self.jobs.append(Job(name, processing_time, priority, {}))
                else:
                    messagebox.showerror("Error", "Invalid job data. Please check your inputs.")
                    return
            except (ValueError, IndexError):
                messagebox.showerror("Error", "Invalid job data. Please check your inputs.")
                return
        
        # Sort jobs by priority (highest first) and processing time
        self.jobs.sort(key=lambda x: (-x.priority, -x.processing_time))
        
        # Distribute jobs across machines to minimize total time
        machine_end_times = [0] * len(self.resources)
        for job in self.jobs:
            # Find machine with earliest end time
            min_end_time_machine = machine_end_times.index(min(machine_end_times))
            # Assign job to this machine
            job.required_resources = {self.resources[min_end_time_machine].id: 1}
            # Update machine end time
            machine_end_times[min_end_time_machine] += job.processing_time
        
        # Run scheduler
        if algorithm == "backtracking":
            scheduler = BacktrackingScheduler(self.jobs, self.resources)
        else:
            scheduler = GeneticScheduler(self.jobs, self.resources)
        
        schedule = scheduler.schedule()
        if schedule:
            self.visualize_schedule(schedule)
        else:
            messagebox.showerror("Error", "Could not find a valid schedule")
    
    def visualize_schedule(self, schedule):
        self.ax.clear()
        
        # Prepare data for visualization
        y_ticks = list(range(len(self.resources)))
        y_labels = [f"Machine {i}" for i in range(len(self.resources))]
        
        for job in schedule.jobs:
            if job.is_scheduled():
                # Find which machine this job is assigned to
                machine_id = list(job.required_resources.keys())[0]
                machine_idx = next(i for i, r in enumerate(self.resources) if r.id == machine_id)
                
                color = self.colors[hash(job.name) % len(self.colors)]
                self.ax.barh(machine_idx, 
                           job.processing_time,
                           left=job.start_time,
                           height=0.3,
                           color=color,
                           label=f"{job.name}(p:{job.priority})")
        
        # Customize the chart
        self.ax.set_yticks(y_ticks)
        self.ax.set_yticklabels(y_labels)
        self.ax.set_xlabel("Time")
        self.ax.grid(True, axis='x', alpha=0.3)
        
        # Add legend
        handles, labels = self.ax.get_legend_handles_labels()
        unique_labels = dict(zip(labels, handles))
        self.ax.legend(unique_labels.values(), unique_labels.keys(), 
                      loc='upper right', bbox_to_anchor=(1.15, 1))
        
        self.fig.tight_layout()
        self.canvas.draw()

    def create_visualization_frame(self):
        viz_frame = ttk.Frame(self.root, padding="10")
        viz_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.fig = Figure(figsize=(8, 6))
        self.ax = self.fig.add_subplot(111)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=viz_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)

def main():
    root = tk.Tk()
    app = SchedulerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main() 