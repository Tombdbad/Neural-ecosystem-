
"""
Interactive Visualization Dashboard for the Neural Ecosystem.
Real-time monitoring with matplotlib and tkinter interface.
Mesa 3.2.0 compatible implementation.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.animation import FuncAnimation
import numpy as np
import threading
import time
from typing import Dict, List, Any, Optional
import json


class VisualizationDashboard:
    """
    Interactive visualization dashboard for real-time ecosystem monitoring.
    
    Provides live charts, metrics display, and control interfaces for
    the Neural Ecosystem simulation with user interaction capabilities.
    """
    
    def __init__(self, model, update_interval=1000):
        """
        Initialize visualization dashboard.
        
        Args:
            model: The Neural Ecosystem model
            update_interval (int): Update interval in milliseconds
        """
        self.model = model
        self.update_interval = update_interval
        self.running = False
        
        # Data storage for visualization
        self.metrics_history = {
            "steps": [],
            "agent_count": [],
            "emergence_score": [],
            "system_health": [],
            "avg_energy": [],
            "avg_neurochemical_balance": [],
            "social_dynamics": []
        }
        
        # Chart configurations
        self.max_history_points = 100
        self.chart_colors = {
            "emergence": "#1f77b4",
            "health": "#ff7f0e", 
            "energy": "#2ca02c",
            "balance": "#d62728",
            "social": "#9467bd"
        }
        
        # User interaction state
        self.simulation_paused = False
        self.speed_multiplier = 1.0
        self.selected_agent = None
        
        self._initialize_ui()
        
        print("VisualizationDashboard initialized - ready for real-time monitoring")
    
    def _initialize_ui(self):
        """Initialize the user interface components."""
        # Main window
        self.root = tk.Tk()
        self.root.title("Neural Ecosystem - Interactive Dashboard")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f0f0f0")
        
        # Create main frame layout
        self._create_control_panel()
        self._create_charts_area()
        self._create_metrics_panel()
        self._create_agent_details_panel()
        
        # Setup animation for real-time updates
        self._setup_animations()
    
    def _create_control_panel(self):
        """Create simulation control panel."""
        control_frame = ttk.LabelFrame(self.root, text="Simulation Controls", padding="5")
        control_frame.grid(row=0, column=0, columnspan=3, sticky="ew", padx=5, pady=5)
        
        # Play/Pause button
        self.play_pause_btn = ttk.Button(
            control_frame, 
            text="Pause",
            command=self._toggle_simulation
        )
        self.play_pause_btn.grid(row=0, column=0, padx=5)
        
        # Speed control
        ttk.Label(control_frame, text="Speed:").grid(row=0, column=1, padx=5)
        self.speed_var = tk.DoubleVar(value=1.0)
        self.speed_scale = ttk.Scale(
            control_frame,
            from_=0.1,
            to=3.0,
            variable=self.speed_var,
            orient="horizontal",
            length=150,
            command=self._update_speed
        )
        self.speed_scale.grid(row=0, column=2, padx=5)
        
        # Reset button
        ttk.Button(
            control_frame,
            text="Reset Simulation",
            command=self._reset_simulation
        ).grid(row=0, column=3, padx=5)
        
        # Add agent button
        ttk.Button(
            control_frame,
            text="Add Agent",
            command=self._add_agent
        ).grid(row=0, column=4, padx=5)
        
        # Export data button
        ttk.Button(
            control_frame,
            text="Export Data",
            command=self._export_data
        ).grid(row=0, column=5, padx=5)
        
        # Status label
        self.status_var = tk.StringVar(value="Status: Running")
        ttk.Label(control_frame, textvariable=self.status_var).grid(row=0, column=6, padx=20)
    
    def _create_charts_area(self):
        """Create the main charts visualization area."""
        charts_frame = ttk.LabelFrame(self.root, text="Real-time Metrics", padding="5")
        charts_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=5, pady=5)
        
        # Configure matplotlib figure
        self.fig, self.axes = plt.subplots(2, 2, figsize=(10, 6))
        self.fig.patch.set_facecolor("#f0f0f0")
        self.fig.suptitle("Neural Ecosystem Live Monitoring", fontsize=14, fontweight="bold")
        
        # Initialize chart areas
        self._setup_chart_axes()
        
        # Embed matplotlib in tkinter
        self.canvas = FigureCanvasTkAgg(self.fig, charts_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Add navigation toolbar
        from matplotlib.backends.backend_tkagg import NavigationToolbar2Tk
        self.toolbar = NavigationToolbar2Tk(self.canvas, charts_frame)
        self.toolbar.update()
    
    def _setup_chart_axes(self):
        """Setup individual chart axes with proper formatting."""
        # Emergence Score Chart (top-left)
        self.axes[0, 0].set_title("Emergence Score", fontweight="bold")
        self.axes[0, 0].set_ylabel("Score (0-1)")
        self.axes[0, 0].set_ylim(0, 1)
        self.axes[0, 0].grid(True, alpha=0.3)
        
        # System Health Chart (top-right)
        self.axes[0, 1].set_title("System Health & Energy", fontweight="bold")
        self.axes[0, 1].set_ylabel("Level (0-1)")
        self.axes[0, 1].set_ylim(0, 1)
        self.axes[0, 1].grid(True, alpha=0.3)
        
        # Neurochemical Balance Chart (bottom-left)
        self.axes[1, 0].set_title("Neurochemical Balance", fontweight="bold")
        self.axes[1, 0].set_ylabel("Balance Score")
        self.axes[1, 0].set_ylim(0, 1)
        self.axes[1, 0].grid(True, alpha=0.3)
        
        # Social Dynamics Chart (bottom-right)
        self.axes[1, 1].set_title("Social Dynamics", fontweight="bold")
        self.axes[1, 1].set_ylabel("Interaction Level")
        self.axes[1, 1].set_ylim(0, 1)
        self.axes[1, 1].grid(True, alpha=0.3)
        
        # Set common x-axis properties
        for ax in self.axes.flat:
            ax.set_xlabel("Simulation Steps")
            ax.tick_params(labelsize=8)
    
    def _create_metrics_panel(self):
        """Create real-time metrics display panel."""
        metrics_frame = ttk.LabelFrame(self.root, text="Live Metrics", padding="5")
        metrics_frame.grid(row=1, column=2, sticky="nsew", padx=5, pady=5)
        
        # Current step display
        self.step_var = tk.StringVar(value="Step: 0")
        ttk.Label(metrics_frame, textvariable=self.step_var, font=("Arial", 12, "bold")).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        # Agent count
        self.agent_count_var = tk.StringVar(value="Agents: 0")
        ttk.Label(metrics_frame, textvariable=self.agent_count_var).grid(row=1, column=0, sticky="w")
        
        # Emergence score
        self.emergence_var = tk.StringVar(value="Emergence: 0.000")
        ttk.Label(metrics_frame, textvariable=self.emergence_var).grid(row=2, column=0, sticky="w")
        
        # System health
        self.health_var = tk.StringVar(value="Health: 0.000")
        ttk.Label(metrics_frame, textvariable=self.health_var).grid(row=3, column=0, sticky="w")
        
        # Average energy
        self.energy_var = tk.StringVar(value="Avg Energy: 0.0")
        ttk.Label(metrics_frame, textvariable=self.energy_var).grid(row=4, column=0, sticky="w")
        
        # Performance metrics
        ttk.Separator(metrics_frame, orient="horizontal").grid(row=5, column=0, columnspan=2, sticky="ew", pady=10)
        
        self.fps_var = tk.StringVar(value="FPS: 0.0")
        ttk.Label(metrics_frame, textvariable=self.fps_var).grid(row=6, column=0, sticky="w")
        
        self.cpu_var = tk.StringVar(value="CPU: 0.0%")
        ttk.Label(metrics_frame, textvariable=self.cpu_var).grid(row=7, column=0, sticky="w")
        
        self.memory_var = tk.StringVar(value="Memory: 0.0%")
        ttk.Label(metrics_frame, textvariable=self.memory_var).grid(row=8, column=0, sticky="w")
    
    def _create_agent_details_panel(self):
        """Create agent selection and details panel."""
        details_frame = ttk.LabelFrame(self.root, text="Agent Details", padding="5")
        details_frame.grid(row=2, column=0, columnspan=3, sticky="ew", padx=5, pady=5)
        
        # Agent selection
        ttk.Label(details_frame, text="Select Agent:").grid(row=0, column=0, padx=5)
        self.agent_var = tk.StringVar()
        self.agent_combo = ttk.Combobox(details_frame, textvariable=self.agent_var, state="readonly")
        self.agent_combo.grid(row=0, column=1, padx=5)
        self.agent_combo.bind("<<ComboboxSelected>>", self._on_agent_selected)
        
        # Agent details display
        self.details_text = tk.Text(details_frame, height=8, width=80, wrap=tk.WORD)
        self.details_text.grid(row=1, column=0, columnspan=6, padx=5, pady=5)
        
        # Scrollbar for details
        details_scroll = ttk.Scrollbar(details_frame, orient="vertical", command=self.details_text.yview)
        details_scroll.grid(row=1, column=6, sticky="ns", pady=5)
        self.details_text.configure(yscrollcommand=details_scroll.set)
    
    def _setup_animations(self):
        """Setup matplotlib animations for real-time updates."""
        self.animation = FuncAnimation(
            self.fig,
            self._update_charts,
            interval=self.update_interval,
            blit=False,
            cache_frame_data=False
        )
    
    def _update_charts(self, frame):
        """Update all charts with current data."""
        if self.simulation_paused:
            return
        
        # Collect current metrics
        self._collect_metrics()
        
        # Update each chart
        self._update_emergence_chart()
        self._update_health_energy_chart()
        self._update_neurochemical_chart()
        self._update_social_dynamics_chart()
        
        # Update UI metrics
        self._update_ui_metrics()
        
        # Update agent list
        self._update_agent_list()
        
        return []
    
    def _collect_metrics(self):
        """Collect current simulation metrics."""
        if not hasattr(self.model, 'agents') or len(self.model.agents) == 0:
            return
        
        # Get current step
        current_step = getattr(self.model, 'steps', 0)
        
        # Calculate metrics
        agent_count = len(self.model.agents)
        emergence_score = self.model.emergence_tracker.get_emergence_score()
        system_health = self.model.resource_manager.get_system_health()
        
        # Calculate average energy
        energies = [getattr(agent, 'energy', 0) for agent in self.model.agents]
        avg_energy = np.mean(energies) / 100.0 if energies else 0.0
        
        # Calculate average neurochemical balance
        balance_scores = []
        for agent in self.model.agents:
            if hasattr(agent, 'neurochemical_system'):
                balance_score = agent.neurochemical_system._calculate_balance_score()
                balance_scores.append(balance_score)
        avg_balance = np.mean(balance_scores) if balance_scores else 0.0
        
        # Calculate social dynamics (placeholder)
        social_dynamics = min(1.0, agent_count / 10.0)
        
        # Store metrics
        self.metrics_history["steps"].append(current_step)
        self.metrics_history["agent_count"].append(agent_count)
        self.metrics_history["emergence_score"].append(emergence_score)
        self.metrics_history["system_health"].append(system_health)
        self.metrics_history["avg_energy"].append(avg_energy)
        self.metrics_history["avg_neurochemical_balance"].append(avg_balance)
        self.metrics_history["social_dynamics"].append(social_dynamics)
        
        # Maintain history size
        for key in self.metrics_history:
            if len(self.metrics_history[key]) > self.max_history_points:
                self.metrics_history[key].pop(0)
    
    def _update_emergence_chart(self):
        """Update emergence score chart."""
        self.axes[0, 0].clear()
        self.axes[0, 0].set_title("Emergence Score", fontweight="bold")
        self.axes[0, 0].set_ylabel("Score (0-1)")
        self.axes[0, 0].set_ylim(0, 1)
        self.axes[0, 0].grid(True, alpha=0.3)
        
        if len(self.metrics_history["steps"]) > 1:
            self.axes[0, 0].plot(
                self.metrics_history["steps"],
                self.metrics_history["emergence_score"],
                color=self.chart_colors["emergence"],
                linewidth=2,
                label="Emergence"
            )
            self.axes[0, 0].legend()
    
    def _update_health_energy_chart(self):
        """Update system health and energy chart."""
        self.axes[0, 1].clear()
        self.axes[0, 1].set_title("System Health & Energy", fontweight="bold")
        self.axes[0, 1].set_ylabel("Level (0-1)")
        self.axes[0, 1].set_ylim(0, 1)
        self.axes[0, 1].grid(True, alpha=0.3)
        
        if len(self.metrics_history["steps"]) > 1:
            self.axes[0, 1].plot(
                self.metrics_history["steps"],
                self.metrics_history["system_health"],
                color=self.chart_colors["health"],
                linewidth=2,
                label="System Health"
            )
            self.axes[0, 1].plot(
                self.metrics_history["steps"],
                self.metrics_history["avg_energy"],
                color=self.chart_colors["energy"],
                linewidth=2,
                label="Avg Energy"
            )
            self.axes[0, 1].legend()
    
    def _update_neurochemical_chart(self):
        """Update neurochemical balance chart."""
        self.axes[1, 0].clear()
        self.axes[1, 0].set_title("Neurochemical Balance", fontweight="bold")
        self.axes[1, 0].set_ylabel("Balance Score")
        self.axes[1, 0].set_ylim(0, 1)
        self.axes[1, 0].grid(True, alpha=0.3)
        
        if len(self.metrics_history["steps"]) > 1:
            self.axes[1, 0].plot(
                self.metrics_history["steps"],
                self.metrics_history["avg_neurochemical_balance"],
                color=self.chart_colors["balance"],
                linewidth=2,
                label="Avg Balance"
            )
            self.axes[1, 0].legend()
    
    def _update_social_dynamics_chart(self):
        """Update social dynamics chart."""
        self.axes[1, 1].clear()
        self.axes[1, 1].set_title("Social Dynamics", fontweight="bold")
        self.axes[1, 1].set_ylabel("Interaction Level")
        self.axes[1, 1].set_ylim(0, 1)
        self.axes[1, 1].grid(True, alpha=0.3)
        
        if len(self.metrics_history["steps"]) > 1:
            self.axes[1, 1].plot(
                self.metrics_history["steps"],
                self.metrics_history["social_dynamics"],
                color=self.chart_colors["social"],
                linewidth=2,
                label="Social Level"
            )
            
            # Add agent count as secondary metric
            agent_counts_normalized = [count / 10.0 for count in self.metrics_history["agent_count"]]
            self.axes[1, 1].plot(
                self.metrics_history["steps"],
                agent_counts_normalized,
                color="#17becf",
                linewidth=1,
                linestyle="--",
                label="Agents/10"
            )
            self.axes[1, 1].legend()
    
    def _update_ui_metrics(self):
        """Update UI metrics display."""
        if hasattr(self.model, 'steps'):
            self.step_var.set(f"Step: {self.model.steps}")
        
        if hasattr(self.model, 'agents'):
            self.agent_count_var.set(f"Agents: {len(self.model.agents)}")
        
        if self.metrics_history["emergence_score"]:
            self.emergence_var.set(f"Emergence: {self.metrics_history['emergence_score'][-1]:.3f}")
        
        if self.metrics_history["system_health"]:
            self.health_var.set(f"Health: {self.metrics_history['system_health'][-1]:.3f}")
        
        if self.metrics_history["avg_energy"]:
            self.energy_var.set(f"Avg Energy: {self.metrics_history['avg_energy'][-1] * 100:.1f}")
        
        # Performance metrics
        if hasattr(self.model, 'resource_manager'):
            perf_stats = self.model.resource_manager.get_performance_stats()
            self.fps_var.set(f"FPS: {perf_stats.get('current_fps', 0):.1f}")
            self.cpu_var.set(f"CPU: {perf_stats.get('cpu_usage', 0):.1f}%")
            self.memory_var.set(f"Memory: {perf_stats.get('memory_usage', 0):.1f}%")
    
    def _update_agent_list(self):
        """Update agent selection combobox."""
        if hasattr(self.model, 'agents'):
            agent_ids = [f"Agent {agent.unique_id}" for agent in self.model.agents]
            self.agent_combo['values'] = agent_ids
    
    def _on_agent_selected(self, event=None):
        """Handle agent selection for detailed view."""
        selected = self.agent_var.get()
        if not selected or not hasattr(self.model, 'agents'):
            return
        
        # Extract agent ID
        try:
            agent_id = int(selected.split()[1])
            selected_agent = next((agent for agent in self.model.agents if agent.unique_id == agent_id), None)
            
            if selected_agent:
                self._display_agent_details(selected_agent)
        except (ValueError, IndexError):
            pass
    
    def _display_agent_details(self, agent):
        """Display detailed information about selected agent."""
        self.details_text.delete(1.0, tk.END)
        
        details = f"=== Agent {agent.unique_id} Details ===\n\n"
        
        # Basic properties
        details += f"Energy: {getattr(agent, 'energy', 0):.1f}\n"
        details += f"Position: {getattr(agent, 'pos', 'Unknown')}\n\n"
        
        # Neurochemical state
        if hasattr(agent, 'neurochemical_system'):
            chemicals = agent.neurochemical_system.chemicals
            details += "Neurochemical State:\n"
            for chemical, level in chemicals.items():
                details += f"  {chemical.title()}: {level:.3f}\n"
            
            balance = agent.neurochemical_system._calculate_balance_score()
            details += f"  Balance Score: {balance:.3f}\n\n"
        
        # Neural network state
        if hasattr(agent, 'neural_network'):
            neural_state = agent.neural_network.get_neural_state()
            details += "Neural Network State:\n"
            details += f"  Perspective Breadth: {neural_state['perspective_breadth']:.3f}\n"
            details += f"  Open-mindedness: {neural_state['open_mindedness']:.3f}\n"
            details += f"  Wisdom Integration: {neural_state['wisdom_integration']:.3f}\n"
            details += f"  Network Activity: {neural_state['network_activity']:.3f}\n\n"
        
        # Memory system
        if hasattr(agent, 'memory_system'):
            memory_summary = agent.memory_system.get_memory_summary()
            details += "Memory System:\n"
            details += f"  Relationships: {memory_summary['relationships']}\n"
            details += f"  Identity Confidence: {memory_summary['identity_confidence']:.3f}\n"
            details += f"  Core Values: {len(memory_summary['identity_core_values'])}\n\n"
        
        # Motivation system
        if hasattr(agent, 'motivation_history') and agent.motivation_history:
            latest_motivation = agent.motivation_history[-1]
            details += "Motivation State:\n"
            details += f"  Overall: {latest_motivation.get('overall_motivation', 0):.3f}\n"
            components = latest_motivation.get('components', {})
            for component, value in components.items():
                details += f"  {component.title()}: {value:.3f}\n"
        
        self.details_text.insert(1.0, details)
    
    def _toggle_simulation(self):
        """Toggle simulation pause/play."""
        self.simulation_paused = not self.simulation_paused
        self.play_pause_btn.config(text="Play" if self.simulation_paused else "Pause")
        self.status_var.set(f"Status: {'Paused' if self.simulation_paused else 'Running'}")
    
    def _update_speed(self, value):
        """Update simulation speed."""
        self.speed_multiplier = float(value)
        # In a full implementation, this would adjust the model's step rate
        print(f"Speed set to: {self.speed_multiplier:.1f}x")
    
    def _reset_simulation(self):
        """Reset the simulation."""
        if messagebox.askyesno("Reset Simulation", "Are you sure you want to reset the simulation?"):
            # Clear metrics history
            for key in self.metrics_history:
                self.metrics_history[key].clear()
            
            # Reset model (in full implementation)
            print("Simulation reset requested")
            self.status_var.set("Status: Reset")
    
    def _add_agent(self):
        """Add a new agent to the simulation."""
        try:
            from main import AutonomousBeing
            new_agent = AutonomousBeing(self.model)
            
            # Find empty position
            import random
            for _ in range(50):  # Try up to 50 times
                x = random.randint(0, self.model.width - 1)
                y = random.randint(0, self.model.height - 1)
                if self.model.grid.is_cell_empty((x, y)):
                    self.model.grid.place_agent(new_agent, (x, y))
                    print(f"Added new agent {new_agent.unique_id} at ({x}, {y})")
                    break
            else:
                print("Could not find empty position for new agent")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add agent: {str(e)}")
    
    def _export_data(self):
        """Export metrics data to JSON file."""
        try:
            from tkinter import filedialog
            filename = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
            )
            
            if filename:
                export_data = {
                    "simulation_metadata": {
                        "steps": getattr(self.model, 'steps', 0),
                        "agents": len(getattr(self.model, 'agents', [])),
                        "export_time": time.time()
                    },
                    "metrics_history": self.metrics_history
                }
                
                with open(filename, 'w') as f:
                    json.dump(export_data, f, indent=2)
                
                messagebox.showinfo("Export Complete", f"Data exported to {filename}")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export data: {str(e)}")
    
    def run(self):
        """Start the visualization dashboard."""
        self.running = True
        
        # Start simulation in separate thread
        simulation_thread = threading.Thread(target=self._run_simulation, daemon=True)
        simulation_thread.start()
        
        # Start GUI main loop
        self.root.mainloop()
        
        self.running = False
    
    def _run_simulation(self):
        """Run the simulation in background thread."""
        while self.running:
            if not self.simulation_paused:
                try:
                    self.model.step()
                    time.sleep(0.1 / self.speed_multiplier)  # Adjust based on speed
                except Exception as e:
                    print(f"Simulation error: {e}")
                    time.sleep(0.1)
            else:
                time.sleep(0.1)
    
    def stop(self):
        """Stop the dashboard and close the window."""
        self.running = False
        if hasattr(self, 'root'):
            self.root.quit()
            self.root.destroy()


def create_dashboard(model):
    """
    Create and return a visualization dashboard for the given model.
    
    Args:
        model: Neural Ecosystem model instance
        
    Returns:
        VisualizationDashboard: Configured dashboard instance
    """
    dashboard = VisualizationDashboard(model, update_interval=500)
    return dashboard


def run_with_dashboard():
    """
    Run the Neural Ecosystem with interactive visualization dashboard.
    
    This function creates a model, initializes the dashboard, and starts
    the interactive visualization for real-time monitoring.
    """
    print("=== Neural Ecosystem - Interactive Visualization Dashboard ===")
    print("Initializing ecosystem with visualization...")
    
    # Import and create model
    from main import NeuralEcosystem
    
    # Create model with moderate size for good visualization
    model = NeuralEcosystem(width=6, height=6, seed=42)
    
    # Add initial agents for interesting dynamics
    from main import AutonomousBeing
    
    initial_agents = 4
    for i in range(initial_agents):
        agent = AutonomousBeing(model)
        x, y = i % 3, i // 3
        model.grid.place_agent(agent, (x + 1, y + 1))
    
    print(f"Model initialized with {len(model.agents)} agents")
    
    # Create and run dashboard
    dashboard = create_dashboard(model)
    
    print("Starting interactive dashboard...")
    print("Dashboard Controls:")
    print("  - Play/Pause: Control simulation")
    print("  - Speed Slider: Adjust simulation speed")
    print("  - Add Agent: Add new autonomous beings")
    print("  - Select Agent: View detailed agent information")
    print("  - Export Data: Save metrics to JSON file")
    print("  - Charts: Real-time emergence, health, balance, and social metrics")
    
    try:
        dashboard.run()
    except KeyboardInterrupt:
        print("\nDashboard stopped by user")
    except Exception as e:
        print(f"Dashboard error: {e}")
    finally:
        dashboard.stop()


if __name__ == "__main__":
    run_with_dashboard()
