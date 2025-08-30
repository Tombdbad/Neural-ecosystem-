"""
System resource management and optimization for the Neural Ecosystem.
Mesa 3.2.0 compatible implementation with hardware monitoring and scaling.
"""

import psutil
import numpy as np
import time
from typing import Dict, List, Any, Optional, Tuple


class SystemResourceManager:
    """
    System-wide resource management for the Neural Ecosystem.
    
    Monitors CPU, memory, and performance metrics while providing
    adaptive scaling based on hardware constraints.
    """
    
    def __init__(self, model):
        """
        Initialize system resource manager.
        
        Args:
            model: The Mesa model instance
        """
        self.model = model
        
        # Performance tracking
        self.cpu_usage_history = []
        self.memory_usage_history = []
        self.fps_history = []
        self.last_step_time = time.time()
        
        # Performance thresholds
        self.cpu_threshold_high = 80.0
        self.memory_threshold_high = 85.0
        self.target_fps = 10.0
        
        # System state
        self.performance_mode = "NORMAL"  # NORMAL, OPTIMIZED, MINIMAL
        self.system_health = 1.0
        
        print("SystemResourceManager initialized - monitoring system resources")
        self._log_initial_system_state()
    
    def _log_initial_system_state(self):
        """Log initial system resource state."""
        cpu_percent = psutil.cpu_percent(interval=0.1)
        memory = psutil.virtual_memory()
        
        print(f"Initial system check:")
        print(f"  CPU Usage: {cpu_percent}%")
        print(f"  Memory Usage: {memory.percent}%")
        print(f"  Available Memory: {memory.available / (1024**3):.2f} GB")
        print(f"  Performance mode: {self.performance_mode}")
    
    def monitor_resources(self) -> Dict[str, float]:
        """
        Monitor current system resource usage.
        
        Returns:
            dict: Current resource usage metrics
        """
        # CPU monitoring
        cpu_percent = psutil.cpu_percent(interval=0.1)
        
        # Memory monitoring
        memory = psutil.virtual_memory()
        memory_percent = memory.percent
        
        # Calculate FPS
        current_time = time.time()
        time_delta = current_time - self.last_step_time
        current_fps = 1.0 / time_delta if time_delta > 0 else 0
        self.last_step_time = current_time
        
        # Store history
        self.cpu_usage_history.append(cpu_percent)
        self.memory_usage_history.append(memory_percent)
        self.fps_history.append(current_fps)
        
        # Maintain history size
        max_history = 50
        if len(self.cpu_usage_history) > max_history:
            self.cpu_usage_history.pop(0)
            self.memory_usage_history.pop(0)
            self.fps_history.pop(0)
        
        return {
            "cpu_usage": cpu_percent,
            "memory_usage": memory_percent,
            "current_fps": current_fps,
            "available_memory_gb": memory.available / (1024**3)
        }
    
    def adaptive_scaling(self, metrics: Dict[str, float]):
        """
        Implement adaptive scaling based on resource usage.
        
        Args:
            metrics (dict): Current resource metrics
        """
        cpu_usage = metrics["cpu_usage"]
        memory_usage = metrics["memory_usage"]
        current_fps = metrics["current_fps"]
        
        # Determine performance mode based on resource usage
        if cpu_usage > self.cpu_threshold_high or memory_usage > self.memory_threshold_high:
            if self.performance_mode != "MINIMAL":
                print(f"High resource usage detected - switching to MINIMAL mode")
                self.performance_mode = "MINIMAL"
        elif cpu_usage > 60 or memory_usage > 70:
            if self.performance_mode != "OPTIMIZED":
                print(f"Moderate resource usage - switching to OPTIMIZED mode")
                self.performance_mode = "OPTIMIZED"
        else:
            if self.performance_mode != "NORMAL":
                print(f"Resources available - switching to NORMAL mode")
                self.performance_mode = "NORMAL"
        
        # Adjust system parameters based on mode
        self._apply_performance_mode()
    
    def _apply_performance_mode(self):
        """Apply performance optimizations based on current mode."""
        if self.performance_mode == "MINIMAL":
            # Reduce update frequencies and complexity
            self.target_fps = 5.0
        elif self.performance_mode == "OPTIMIZED":
            # Moderate optimizations
            self.target_fps = 7.0
        else:  # NORMAL
            # Full performance
            self.target_fps = 10.0
    
    def get_system_health(self) -> float:
        """
        Calculate overall system health score.
        
        Returns:
            float: Health score (0.0 to 1.0)
        """
        if not self.cpu_usage_history or not self.memory_usage_history:
            return 1.0
        
        # Calculate average resource usage
        avg_cpu = np.mean(self.cpu_usage_history[-10:])  # Last 10 measurements
        avg_memory = np.mean(self.memory_usage_history[-10:])
        
        # Health decreases with high resource usage
        cpu_health = max(0, 1.0 - (avg_cpu / 100.0))
        memory_health = max(0, 1.0 - (avg_memory / 100.0))
        
        # FPS health
        if self.fps_history:
            avg_fps = np.mean(self.fps_history[-10:])
            fps_health = min(1.0, avg_fps / self.target_fps)
        else:
            fps_health = 1.0
        
        # Combined health score
        self.system_health = (cpu_health + memory_health + fps_health) / 3.0
        return self.system_health
    
    def get_performance_stats(self) -> Dict[str, Any]:
        """
        Get comprehensive performance statistics.
        
        Returns:
            dict: Performance statistics
        """
        metrics = self.monitor_resources()
        
        return {
            "current_fps": metrics["current_fps"],
            "target_fps": self.target_fps,
            "cpu_usage": metrics["cpu_usage"],
            "memory_usage": metrics["memory_usage"],
            "available_memory_gb": metrics["available_memory_gb"],
            "performance_mode": self.performance_mode,
            "system_health": self.get_system_health(),
            "avg_cpu_usage": np.mean(self.cpu_usage_history) if self.cpu_usage_history else 0,
            "avg_memory_usage": np.mean(self.memory_usage_history) if self.memory_usage_history else 0,
            "avg_fps": np.mean(self.fps_history) if self.fps_history else 0
        }
    
    def step(self):
        """Update resource manager for one simulation step."""
        # Monitor current resources
        metrics = self.monitor_resources()
        
        # Apply adaptive scaling
        self.adaptive_scaling(metrics)
        
        # Log performance issues if detected
        if metrics["cpu_usage"] > self.cpu_threshold_high:
            print(f"Warning: High CPU usage: {metrics['cpu_usage']:.1f}%")
        
        if metrics["memory_usage"] > self.memory_threshold_high:
            print(f"Warning: High memory usage: {metrics['memory_usage']:.1f}%")
    
    def optimize_for_replit(self):
        """Apply Replit-specific optimizations."""
        print("Applying Replit environment optimizations...")
        
        # Conservative settings for shared environment
        self.cpu_threshold_high = 70.0
        self.memory_threshold_high = 75.0
        self.target_fps = 8.0
        
        print("Replit optimizations applied")
    
    def get_resource_recommendations(self) -> List[str]:
        """
        Get recommendations for resource optimization.
        
        Returns:
            list: List of optimization recommendations
        """
        recommendations = []
        
        if self.cpu_usage_history:
            avg_cpu = np.mean(self.cpu_usage_history[-10:])
            if avg_cpu > 75:
                recommendations.append("Consider reducing agent count or simulation complexity")
            elif avg_cpu < 30:
                recommendations.append("Resources available - can increase simulation complexity")
        
        if self.memory_usage_history:
            avg_memory = np.mean(self.memory_usage_history[-10:])
            if avg_memory > 80:
                recommendations.append("High memory usage - consider limiting history sizes")
        
        if self.fps_history:
            avg_fps = np.mean(self.fps_history[-10:])
            if avg_fps < self.target_fps * 0.8:
                recommendations.append("Low FPS detected - performance optimizations recommended")
        
        return recommendations


import time
import psutil
import numpy as np
from typing import Dict, List, Any


class SystemResourceManager:
    """
    System resource monitoring and management for the Neural Ecosystem.
    
    Monitors CPU, RAM, storage usage and provides intelligent scaling,
    graceful degradation, and efficiency optimization.
    """
    
    def __init__(self):
        """Initialize the system resource manager."""
        self.cpu_usage_history = []
        self.memory_usage_history = []
        self.performance_stats = {}
        self.last_update = time.time()
        
        print("SystemResourceManager initialized - monitoring system resources")
    
    def update_resources(self):
        """Update resource monitoring data."""
        try:
            # Get current resource usage
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory = psutil.virtual_memory()
            
            # Store in history (keep last 100 readings)
            self.cpu_usage_history.append(cpu_percent)
            self.memory_usage_history.append(memory.percent)
            
            if len(self.cpu_usage_history) > 100:
                self.cpu_usage_history.pop(0)
            if len(self.memory_usage_history) > 100:
                self.memory_usage_history.pop(0)
            
            # Update performance stats
            self.performance_stats = {
                'cpu_current': cpu_percent,
                'cpu_average': np.mean(self.cpu_usage_history) if self.cpu_usage_history else 0,
                'memory_current': memory.percent,
                'memory_average': np.mean(self.memory_usage_history) if self.memory_usage_history else 0,
                'memory_available': memory.available / (1024**3),  # GB
                'last_update': time.time()
            }
            
            self.last_update = time.time()
            
        except Exception as e:
            print(f"Resource monitoring error: {e}")
    
    def get_performance_stats(self) -> Dict[str, Any]:
        """Get current performance statistics."""
        return self.performance_stats.copy()
    
    def get_resource_status(self) -> Dict[str, Any]:
        """Get overall resource status."""
        return {
            'cpu_usage': self.performance_stats.get('cpu_current', 0),
            'memory_usage': self.performance_stats.get('memory_current', 0),
            'memory_available_gb': self.performance_stats.get('memory_available', 0),
            'status': 'healthy' if self.performance_stats.get('cpu_current', 0) < 80 else 'high_load'
        }


class SystemResourceManager:
    """
    System-level resource manager for the Neural Ecosystem.
    
    Monitors CPU, memory, and system resources to ensure optimal
    performance and graceful scaling of the simulation.
    """
    
    def __init__(self, model):
        """
        Initialize system resource manager.
        
        Args:
            model: The Mesa model instance
        """
        self.model = model
        self.initialized_at = time.time()
        
        # Resource monitoring
        self.cpu_usage_history = []
        self.memory_usage_history = []
        self.performance_metrics = {}
        
        # Resource limits and thresholds
        self.cpu_threshold_warning = 80.0  # Percentage
        self.cpu_threshold_critical = 95.0
        self.memory_threshold_warning = 80.0  # Percentage
        self.memory_threshold_critical = 95.0
        
        # Performance optimization
        self.target_fps = 10  # Target simulation steps per second
        self.max_agents = 100  # Maximum agents before scaling adjustments
        self.scaling_factor = 1.0
        
        # System state
        self.system_health = 1.0
        self.performance_mode = "normal"  # normal, optimized, degraded
        self.last_optimization = time.time()
        
        # Hibernation and efficiency states
        self.hibernation_enabled = False
        self.compression_enabled = False
        self.load_balancing_active = False
        
        print("SystemResourceManager initialized - monitoring system resources")
    
    def step(self):
        """Update resource manager for one simulation step."""
        self._monitor_resources()
        self._optimize_performance()
    
    def _monitor_resources(self):
        """Monitor system resources."""
        try:
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory = psutil.virtual_memory()
            
            self.cpu_usage_history.append(cpu_percent)
            self.memory_usage_history.append(memory.percent)
            
            # Limit history size
            if len(self.cpu_usage_history) > 100:
                self.cpu_usage_history.pop(0)
            if len(self.memory_usage_history) > 100:
                self.memory_usage_history.pop(0)
            
            # Update system health
            self._calculate_system_health(cpu_percent, memory.percent)
            
        except Exception as e:
            print(f"Resource monitoring error: {e}")
    
    def _calculate_system_health(self, cpu_percent: float, memory_percent: float):
        """Calculate overall system health score."""
        cpu_health = max(0, 1.0 - (cpu_percent / 100.0))
        memory_health = max(0, 1.0 - (memory_percent / 100.0))
        
        self.system_health = (cpu_health + memory_health) / 2.0
        
        # Update performance mode based on health
        if self.system_health > 0.8:
            self.performance_mode = "normal"
        elif self.system_health > 0.6:
            self.performance_mode = "optimized"
        else:
            self.performance_mode = "degraded"
    
    def _optimize_performance(self):
        """Optimize performance based on current conditions."""
        current_time = time.time()
        
        # Only optimize every 5 seconds
        if current_time - self.last_optimization < 5.0:
            return
        
        self.last_optimization = current_time
        
        # Adjust scaling factor based on performance
        if self.performance_mode == "degraded":
            self.scaling_factor = 0.5
        elif self.performance_mode == "optimized":
            self.scaling_factor = 0.8
        else:
            self.scaling_factor = 1.0
    
    def get_system_health(self) -> float:
        """Get current system health score."""
        return self.system_health
    
    def get_resource_status(self) -> Dict[str, Any]:
        """Get current resource status."""
        try:
            cpu_percent = psutil.cpu_percent()
            memory = psutil.virtual_memory()
            
            return {
                "cpu_usage": cpu_percent,
                "memory_usage": memory.percent,
                "available_memory_gb": memory.available / (1024**3),
                "system_health": self.system_health,
                "performance_mode": self.performance_mode,
                "scaling_factor": self.scaling_factor
            }
        except Exception:
            return {
                "cpu_usage": 0,
                "memory_usage": 0,
                "available_memory_gb": 0,
                "system_health": self.system_health,
                "performance_mode": self.performance_mode,
                "scaling_factor": self.scaling_factor
            }
        
        print("SystemResourceManager initialized - monitoring system resources")
        self._initial_system_check()
    
    def _initial_system_check(self):
        """Perform initial system resource check."""
        try:
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory = psutil.virtual_memory()
            
            print(f"Initial system check:")
            print(f"  CPU Usage: {cpu_percent:.1f}%")
            print(f"  Memory Usage: {memory.percent:.1f}%")
            print(f"  Available Memory: {memory.available / (1024**3):.2f} GB")
            
            # Set initial performance mode based on resources
            if cpu_percent > self.cpu_threshold_warning or memory.percent > self.memory_threshold_warning:
                self.performance_mode = "optimized"
                print("  Performance mode: OPTIMIZED (high resource usage detected)")
            else:
                self.performance_mode = "normal"
                print("  Performance mode: NORMAL")
                
        except Exception as e:
            print(f"Warning: Could not perform initial system check: {e}")
            self.performance_mode = "normal"
    
    def monitor_resources(self) -> Dict[str, float]:
        """
        Monitor current system resource usage.
        
        Returns:
            dict: Current resource usage metrics
        """
        try:
            # CPU monitoring
            cpu_percent = psutil.cpu_percent(interval=0.01)  # Quick sample
            
            # Memory monitoring
            memory = psutil.virtual_memory()
            memory_percent = memory.percent
            
            # Disk I/O (if needed for large simulations)
            disk_usage = psutil.disk_usage('/').percent
            
            # Process-specific metrics
            process = psutil.Process()
            process_memory = process.memory_info().rss / (1024**2)  # MB
            
            metrics = {
                "cpu_percent": cpu_percent,
                "memory_percent": memory_percent,
                "disk_percent": disk_usage,
                "process_memory_mb": process_memory,
                "available_memory_gb": memory.available / (1024**3),
                "timestamp": time.time()
            }
            
            # Store in history
            self.cpu_usage_history.append(cpu_percent)
            self.memory_usage_history.append(memory_percent)
            
            # Maintain history size
            max_history = 60  # Keep last 60 measurements
            if len(self.cpu_usage_history) > max_history:
                self.cpu_usage_history.pop(0)
            if len(self.memory_usage_history) > max_history:
                self.memory_usage_history.pop(0)
            
            return metrics
            
        except Exception as e:
            print(f"Warning: Resource monitoring failed: {e}")
            return {
                "cpu_percent": 50.0,
                "memory_percent": 50.0,
                "disk_percent": 50.0,
                "process_memory_mb": 100.0,
                "available_memory_gb": 1.0,
                "timestamp": time.time()
            }
    
    def intelligent_scaling(self, target_complexity: float = 1.0) -> Dict[str, Any]:
        """
        Intelligently scale simulation complexity based on available resources.
        
        Args:
            target_complexity (float): Desired complexity level (0.0 to 1.0)
        
        Returns:
            dict: Scaling decisions and parameters
        """
        metrics = self.monitor_resources()
        
        # Determine optimal scaling based on resources
        cpu_load = metrics["cpu_percent"]
        memory_load = metrics["memory_percent"]
        
        # Calculate resource pressure
        resource_pressure = max(
            cpu_load / 100.0,
            memory_load / 100.0
        )
        
        # Adjust scaling factor
        if resource_pressure > 0.9:  # Critical pressure
            self.scaling_factor = 0.5
            recommended_mode = "degraded"
        elif resource_pressure > 0.7:  # High pressure
            self.scaling_factor = 0.7
            recommended_mode = "optimized"
        elif resource_pressure < 0.3:  # Low pressure
            self.scaling_factor = min(1.5, self.scaling_factor + 0.1)
            recommended_mode = "normal"
        else:  # Normal pressure
            self.scaling_factor = 1.0
            recommended_mode = "normal"
        
        # Calculate optimal agent count
        base_agents = len(self.model.agents) if hasattr(self.model, 'agents') else 1
        optimal_agents = min(
            self.max_agents,
            int(base_agents * self.scaling_factor)
        )
        
        scaling_decisions = {
            "scaling_factor": self.scaling_factor,
            "recommended_mode": recommended_mode,
            "optimal_agent_count": optimal_agents,
            "resource_pressure": resource_pressure,
            "should_hibernate": resource_pressure > 0.95,
            "should_compress": resource_pressure > 0.8,
            "should_load_balance": base_agents > 20
        }
        
        # Update performance mode if needed
        if recommended_mode != self.performance_mode:
            self.performance_mode = recommended_mode
            print(f"Performance mode changed to: {recommended_mode}")
        
        return scaling_decisions
    
    def graceful_degradation(self) -> Dict[str, bool]:
        """
        Implement graceful degradation when resources are limited.
        
        Returns:
            dict: Degradation measures applied
        """
        metrics = self.monitor_resources()
        degradation_applied = {
            "reduced_agent_processing": False,
            "simplified_calculations": False,
            "reduced_data_collection": False,
            "hibernation_activated": False,
            "memory_compression": False
        }
        
        # Apply degradation measures based on resource pressure
        if metrics["cpu_percent"] > self.cpu_threshold_critical:
            # Reduce agent processing frequency
            degradation_applied["reduced_agent_processing"] = True
            degradation_applied["simplified_calculations"] = True
            print("Applied CPU degradation measures")
        
        if metrics["memory_percent"] > self.memory_threshold_critical:
            # Reduce memory usage
            degradation_applied["reduced_data_collection"] = True
            degradation_applied["memory_compression"] = True
            self.compression_enabled = True
            print("Applied memory degradation measures")
        
        # Extreme measures for critical resource shortage
        if (metrics["cpu_percent"] > 98 or metrics["memory_percent"] > 98):
            degradation_applied["hibernation_activated"] = True
            self.hibernation_enabled = True
            print("Emergency hibernation activated")
        
        return degradation_applied
    
    def efficiency_optimization(self) -> Dict[str, Any]:
        """
        Optimize efficiency by prioritizing active elements.
        
        Returns:
            dict: Optimization results and recommendations
        """
        agents = list(self.model.agents) if hasattr(self.model, 'agents') else []
        
        optimization_results = {
            "active_agents": 0,
            "hibernated_agents": 0,
            "processing_priorities": {},
            "memory_optimizations": [],
            "computational_savings": 0.0
        }
        
        if not agents:
            return optimization_results
        
        # Classify agents by activity level
        active_agents = []
        inactive_agents = []
        
        for agent in agents:
            # Determine activity based on energy and recent changes
            energy = getattr(agent, 'energy', 50)
            
            # Consider agent active if energy > 20 and not in hibernation
            if energy > 20 and not getattr(agent, 'hibernating', False):
                active_agents.append(agent)
            else:
                inactive_agents.append(agent)
        
        # Set processing priorities
        optimization_results["active_agents"] = len(active_agents)
        optimization_results["hibernated_agents"] = len(inactive_agents)
        
        # Hibernate low-energy agents to save resources
        for agent in inactive_agents:
            if hasattr(agent, 'hibernating'):
                agent.hibernating = True
        
        # Prioritize processing for active agents
        for i, agent in enumerate(active_agents):
            priority = 1.0 - (i / len(active_agents))  # Higher priority for first agents
            optimization_results["processing_priorities"][agent.unique_id] = priority
        
        # Calculate computational savings
        total_agents = len(agents)
        if total_agents > 0:
            savings_ratio = len(inactive_agents) / total_agents
            optimization_results["computational_savings"] = savings_ratio * 0.3  # 30% savings per hibernated agent
        
        return optimization_results
    
    def load_balancing(self) -> Dict[str, Any]:
        """
        Implement load balancing across available resources.
        
        Returns:
            dict: Load balancing configuration
        """
        metrics = self.monitor_resources()
        agents = list(self.model.agents) if hasattr(self.model, 'agents') else []
        
        # Calculate optimal batch sizes for agent processing
        cpu_cores = psutil.cpu_count(logical=False)
        agent_count = len(agents)
        
        if agent_count > 0 and cpu_cores > 1:
            # Distribute agents across processing batches
            batch_size = max(1, agent_count // cpu_cores)
            batches = [agents[i:i+batch_size] for i in range(0, agent_count, batch_size)]
        else:
            batches = [agents] if agents else []
        
        load_balance_config = {
            "batch_count": len(batches),
            "batch_sizes": [len(batch) for batch in batches],
            "cpu_cores": cpu_cores,
            "load_per_core": agent_count / cpu_cores if cpu_cores > 0 else 0,
            "balancing_efficiency": min(1.0, cpu_cores / max(1, len(batches))),
            "processing_batches": batches
        }
        
        self.load_balancing_active = len(batches) > 1
        
        return load_balance_config
    
    def hibernation_states(self, agents: List) -> Dict[str, Any]:
        """
        Manage hibernation states for inactive agents.
        
        Args:
            agents (list): List of agents to manage
        
        Returns:
            dict: Hibernation management results
        """
        hibernation_results = {
            "total_agents": len(agents),
            "hibernated_count": 0,
            "active_count": 0,
            "memory_saved_mb": 0.0,
            "cpu_saved_percent": 0.0
        }
        
        for agent in agents:
            energy = getattr(agent, 'energy', 50)
            
            # Hibernation criteria
            should_hibernate = (
                energy < 10 or  # Very low energy
                getattr(agent, 'inactive_steps', 0) > 20  # Long inactivity
            )
            
            if should_hibernate and not getattr(agent, 'hibernating', False):
                # Enter hibernation
                agent.hibernating = True
                hibernation_results["hibernated_count"] += 1
                hibernation_results["memory_saved_mb"] += 2.0  # Estimated savings
                hibernation_results["cpu_saved_percent"] += 0.5  # Estimated savings
                
            elif not should_hibernate and getattr(agent, 'hibernating', False):
                # Exit hibernation
                agent.hibernating = False
                hibernation_results["active_count"] += 1
        
        return hibernation_results
    
    def step(self):
        """Update resource manager for one simulation step."""
        # Monitor current resources
        metrics = self.monitor_resources()
        self.performance_metrics = metrics
        
        # Update system health based on resource usage
        cpu_health = 1.0 - (metrics["cpu_percent"] / 100.0)
        memory_health = 1.0 - (metrics["memory_percent"] / 100.0)
        self.system_health = (cpu_health + memory_health) / 2.0
        
        # Apply optimizations if needed
        current_time = time.time()
        if current_time - self.last_optimization > 5.0:  # Optimize every 5 seconds
            scaling_decisions = self.intelligent_scaling()
            
            # Apply graceful degradation if resources are critical
            if metrics["cpu_percent"] > self.cpu_threshold_warning or \
               metrics["memory_percent"] > self.memory_threshold_warning:
                self.graceful_degradation()
            
            # Optimize efficiency
            self.efficiency_optimization()
            
            # Apply load balancing if many agents
            if hasattr(self.model, 'agents') and len(self.model.agents) > 10:
                self.load_balancing()
            
            self.last_optimization = current_time
    
    def get_system_health(self) -> float:
        """Get current system health score (0.0 to 1.0)."""
        return self.system_health
    
    def get_performance_stats(self) -> Dict[str, Any]:
        """
        Get performance statistics for dashboard monitoring.
        
        Returns:
            dict: Performance metrics and statistics
        """
        current_metrics = self.monitor_resources()
        
        return {
            "current_fps": 1.0 / max(0.1, time.time() - self.last_optimization),
            "target_fps": self.target_fps,
            "cpu_usage": current_metrics.get("cpu_percent", 0),
            "memory_usage": current_metrics.get("memory_percent", 0),
            "available_memory_gb": current_metrics.get("available_memory_gb", 0),
            "performance_mode": self.performance_mode,
            "system_health": self.system_health,
            "avg_cpu_usage": np.mean(self.cpu_usage_history) if self.cpu_usage_history else 0,
            "avg_memory_usage": np.mean(self.memory_usage_history) if self.memory_usage_history else 0,
            "scaling_factor": self.scaling_factor
        }

    def get_resource_report(self) -> Dict[str, Any]:
        """
        Get comprehensive resource usage report.
        
        Returns:
            dict: Detailed resource analysis
        """
        current_metrics = self.monitor_resources()
        
        return {
            "current_metrics": current_metrics,
            "system_health": self.system_health,
            "performance_mode": self.performance_mode,
            "scaling_factor": self.scaling_factor,
            "resource_history": {
                "cpu_trend": np.mean(self.cpu_usage_history[-10:]) if self.cpu_usage_history else 0,
                "memory_trend": np.mean(self.memory_usage_history[-10:]) if self.memory_usage_history else 0,
                "cpu_volatility": np.std(self.cpu_usage_history[-10:]) if len(self.cpu_usage_history) > 1 else 0,
                "memory_volatility": np.std(self.memory_usage_history[-10:]) if len(self.memory_usage_history) > 1 else 0
            },
            "optimization_status": {
                "hibernation_enabled": self.hibernation_enabled,
                "compression_enabled": self.compression_enabled,
                "load_balancing_active": self.load_balancing_active
            },
            "recommendations": self._get_optimization_recommendations(current_metrics)
        }
    
    def _get_optimization_recommendations(self, metrics: Dict) -> List[str]:
        """
        Get optimization recommendations based on current metrics.
        
        Args:
            metrics (dict): Current system metrics
        
        Returns:
            list: List of optimization recommendations
        """
        recommendations = []
        
        if metrics["cpu_percent"] > self.cpu_threshold_warning:
            recommendations.append("Consider reducing agent count or complexity")
            
        if metrics["memory_percent"] > self.memory_threshold_warning:
            recommendations.append("Enable memory compression or reduce data collection")
            
        if metrics["cpu_percent"] < 30 and metrics["memory_percent"] < 30:
            recommendations.append("Resources available for simulation expansion")
            
        if len(self.model.agents) > 50 if hasattr(self.model, 'agents') else False:
            recommendations.append("Consider enabling load balancing")
            
        if not recommendations:
            recommendations.append("System running optimally")
        
        return recommendations
