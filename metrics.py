"""
Metrics and tracking for emergence patterns in the Neural Ecosystem.
Mesa 3.2.0 compatible implementation with DataCollector integration.
"""

import numpy as np
import json
from typing import Dict, List, Any, Optional, Tuple
import mesa


class EmergenceTracker:
    """
    Track and analyze emergence patterns in the ecosystem.
    
    This class monitors various metrics to identify emergent behaviors,
    social dynamics, and system-level patterns that arise from
    individual agent interactions.
    """
    
    def __init__(self, model):
        """
        Initialize emergence tracker.
        
        Args:
            model: The Mesa model instance
        """
        self.model = model
        self.initialized_at = model.steps if hasattr(model, 'steps') else 0
        
        # Emergence metrics
        self.emergence_score = 0.0
        self.complexity_measure = 0.0
        self.coherence_measure = 0.0
        self.diversity_measure = 0.0
        
        # Historical tracking
        self.emergence_history = []
        self.pattern_history = []
        self.social_dynamics_history = []
        
        # Pattern detection
        self.detected_patterns = {}
        self.pattern_stability = {}
        self.emergent_behaviors = {}
        
        # Thresholds for emergence detection
        self.emergence_threshold = 0.6
        self.pattern_threshold = 0.7
        self.stability_threshold = 0.8
        
        print("EmergenceTracker initialized - monitoring ecosystem patterns")
    
    def calculate_emergence_score(self) -> float:
        """
        Calculate overall emergence score for the ecosystem.
        
        Returns:
            float: Emergence score (0.0 to 1.0)
        """
        if not hasattr(self.model, 'agents') or len(self.model.agents) == 0:
            return 0.0
        
        # Component scores
        complexity = self._calculate_complexity()
        coherence = self._calculate_coherence()
        diversity = self._calculate_diversity()
        social_dynamics = self._calculate_social_dynamics()
        
        # Weighted combination
        self.emergence_score = (
            complexity * 0.3 +
            coherence * 0.25 +
            diversity * 0.25 +
            social_dynamics * 0.2
        )
        
        self.complexity_measure = complexity
        self.coherence_measure = coherence
        self.diversity_measure = diversity
        
        return self.emergence_score
    
    def _calculate_complexity(self) -> float:
        """
        Calculate system complexity based on agent interactions and behaviors.
        
        Returns:
            float: Complexity measure (0.0 to 1.0)
        """
        agents = list(self.model.agents)
        if len(agents) < 2:
            return 0.1
        
        # Measure behavioral diversity
        behavior_types = set()
        energy_variance = []
        
        for agent in agents:
            # Basic behavior classification based on energy and position
            energy = getattr(agent, 'energy', 50)
            energy_variance.append(energy)
            
            # Classify behavior based on energy level
            if energy > 80:
                behavior_types.add("high_energy")
            elif energy > 50:
                behavior_types.add("moderate_energy")
            else:
                behavior_types.add("low_energy")
        
        # Calculate complexity factors
        behavioral_diversity = len(behavior_types) / 3.0  # Normalize by max types
        energy_diversity = float(np.std(energy_variance)) / 50.0 if len(energy_variance) > 1 else 0
        interaction_complexity = float(min(1.0, len(agents) / 10.0))  # More agents = more complexity
        
        complexity = (behavioral_diversity + energy_diversity + interaction_complexity) / 3.0
        return float(min(1.0, complexity))
    
    def _calculate_coherence(self) -> float:
        """
        Calculate system coherence based on coordination and synchronization.
        
        Returns:
            float: Coherence measure (0.0 to 1.0)
        """
        agents = list(self.model.agents)
        if len(agents) < 2:
            return 0.5
        
        # Measure coordination through energy synchronization
        energies = [getattr(agent, 'energy', 50) for agent in agents]
        
        # Calculate synchronization
        energy_mean = np.mean(energies)
        energy_std = np.std(energies)
        
        # Higher coherence when agents have similar energy levels
        if energy_mean > 0:
            coherence = 1.0 - float(min(1.0, float(energy_std) / float(energy_mean)))
        else:
            coherence = 0.5
        
        # Factor in spatial coordination if positions are available
        spatial_coherence = self._calculate_spatial_coherence(agents)
        
        return (coherence + spatial_coherence) / 2.0
    
    def _calculate_spatial_coherence(self, agents: List) -> float:
        """
        Calculate spatial coherence based on agent positioning.
        
        Args:
            agents (list): List of agents
        
        Returns:
            float: Spatial coherence measure
        """
        positioned_agents = [agent for agent in agents if hasattr(agent, 'pos') and agent.pos]
        
        if len(positioned_agents) < 2:
            return 0.5
        
        # Calculate average distance between agents
        distances = []
        positions = [agent.pos for agent in positioned_agents]
        
        for i, pos1 in enumerate(positions):
            for j, pos2 in enumerate(positions[i+1:], i+1):
                distance = np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
                distances.append(distance)
        
        if not distances:
            return 0.5
        
        avg_distance = np.mean(distances)
        max_possible_distance = np.sqrt(self.model.width**2 + self.model.height**2)
        
        # Coherence inversely related to average distance
        spatial_coherence = 1.0 - min(1.0, avg_distance / max_possible_distance)
        
        return spatial_coherence
    
    def _calculate_diversity(self) -> float:
        """
        Calculate system diversity based on agent variations.
        
        Returns:
            float: Diversity measure (0.0 to 1.0)
        """
        agents = list(self.model.agents)
        if len(agents) < 2:
            return 0.1
        
        # Measure diversity across multiple dimensions
        energy_values = [getattr(agent, 'energy', 50) for agent in agents]
        
        # Energy diversity
        energy_range = max(energy_values) - min(energy_values)
        energy_diversity = float(min(1.0, energy_range / 100.0))
        
        # Behavioral diversity (placeholder for more complex analysis)
        behavioral_diversity = 0.5  # Will be enhanced in future implementations
        
        # Spatial diversity
        spatial_diversity = self._calculate_spatial_diversity(agents)
        
        diversity = (energy_diversity + behavioral_diversity + spatial_diversity) / 3.0
        return diversity
    
    def _calculate_spatial_diversity(self, agents: List) -> float:
        """
        Calculate spatial diversity based on agent distribution.
        
        Args:
            agents (list): List of agents
        
        Returns:
            float: Spatial diversity measure
        """
        positioned_agents = [agent for agent in agents if hasattr(agent, 'pos') and agent.pos]
        
        if len(positioned_agents) < 2:
            return 0.3
        
        # Calculate how spread out agents are
        positions = [agent.pos for agent in positioned_agents]
        x_coords = [pos[0] for pos in positions]
        y_coords = [pos[1] for pos in positions]
        
        x_spread = max(x_coords) - min(x_coords) if x_coords else 0
        y_spread = max(y_coords) - min(y_coords) if y_coords else 0
        
        # Normalize by grid size
        x_diversity = x_spread / (self.model.width - 1) if self.model.width > 1 else 0
        y_diversity = y_spread / (self.model.height - 1) if self.model.height > 1 else 0
        
        return (x_diversity + y_diversity) / 2.0
    
    def _calculate_social_dynamics(self) -> float:
        """
        Calculate social dynamics measure based on agent interactions.
        
        Returns:
            float: Social dynamics measure (0.0 to 1.0)
        """
        agents = list(self.model.agents)
        if len(agents) < 2:
            return 0.1
        
        # Basic social dynamics based on proximity and cooperation potential
        social_score = 0.0
        interaction_count = 0
        
        for i, agent1 in enumerate(agents):
            for agent2 in agents[i+1:]:
                # Calculate potential interaction strength
                if hasattr(agent1, 'pos') and hasattr(agent2, 'pos') and agent1.pos and agent2.pos:
                    distance = np.sqrt(
                        (agent1.pos[0] - agent2.pos[0])**2 + 
                        (agent1.pos[1] - agent2.pos[1])**2
                    )
                    
                    # Closer agents have higher interaction potential
                    if distance <= 2:  # Adjacent or nearby
                        interaction_strength = 1.0 - (distance / 2.0)
                        social_score += interaction_strength
                        interaction_count += 1
        
        if interaction_count > 0:
            return social_score / interaction_count
        else:
            return 0.2
    
    def detect_emergent_patterns(self) -> Dict[str, Any]:
        """
        Detect emergent patterns in the ecosystem.
        
        Returns:
            dict: Detected patterns and their characteristics
        """
        patterns = {
            "collective_behaviors": [],
            "self_organization": {},
            "adaptive_responses": [],
            "social_structures": {}
        }
        
        agents = list(self.model.agents)
        if len(agents) < 2:
            return patterns
        
        # Detect collective movement patterns
        if self._detect_collective_movement(agents):
            patterns["collective_behaviors"].append({
                "type": "coordinated_movement",
                "strength": 0.7,
                "participants": len(agents)
            })
        
        # Detect energy sharing patterns
        if self._detect_energy_cooperation(agents):
            patterns["collective_behaviors"].append({
                "type": "energy_cooperation",
                "strength": 0.6,
                "participants": len(agents)
            })
        
        # Detect spatial organization
        spatial_organization = self._detect_spatial_organization(agents)
        if spatial_organization:
            patterns["self_organization"] = spatial_organization
        
        return patterns
    
    def _detect_collective_movement(self, agents: List) -> bool:
        """
        Detect if agents are moving collectively.
        
        Args:
            agents (list): List of agents to analyze
        
        Returns:
            bool: True if collective movement detected
        """
        # Placeholder for collective movement detection
        # In future implementations, this would analyze movement vectors
        return len(agents) > 3 and np.random.random() > 0.7
    
    def _detect_energy_cooperation(self, agents: List) -> bool:
        """
        Detect if agents are cooperating through energy sharing.
        
        Args:
            agents (list): List of agents to analyze
        
        Returns:
            bool: True if energy cooperation detected
        """
        # Analyze energy distribution
        energies = [getattr(agent, 'energy', 50) for agent in agents]
        energy_std = np.std(energies)
        
        # Low standard deviation suggests energy sharing
        return bool(energy_std < 15.0) and len(agents) > 1
    
    def _detect_spatial_organization(self, agents: List) -> Optional[Dict]:
        """
        Detect spatial organization patterns.
        
        Args:
            agents (list): List of agents to analyze
        
        Returns:
            dict or None: Spatial organization data if detected
        """
        positioned_agents = [agent for agent in agents if hasattr(agent, 'pos') and agent.pos]
        
        if len(positioned_agents) < 3:
            return None
        
        # Basic clustering analysis
        positions = [agent.pos for agent in positioned_agents]
        center_x = np.mean([pos[0] for pos in positions])
        center_y = np.mean([pos[1] for pos in positions])
        
        # Calculate if agents are clustered around center
        distances_to_center = [
            np.sqrt((pos[0] - center_x)**2 + (pos[1] - center_y)**2)
            for pos in positions
        ]
        
        avg_distance = np.mean(distances_to_center)
        
        if avg_distance < 2.0:  # Clustered
            return {
                "type": "clustering",
                "center": (center_x, center_y),
                "tightness": 1.0 - (avg_distance / 2.0),
                "size": len(positioned_agents)
            }
        
        return None
    
    def step(self):
        """Update emergence tracker for one simulation step."""
        # Calculate current emergence metrics
        current_score = self.calculate_emergence_score()
        
        # Record historical data
        self.emergence_history.append({
            "step": self.model.steps,
            "emergence_score": current_score,
            "complexity": self.complexity_measure,
            "coherence": self.coherence_measure,
            "diversity": self.diversity_measure
        })
        
        # Detect patterns
        patterns = self.detect_emergent_patterns()
        self.pattern_history.append({
            "step": self.model.steps,
            "patterns": patterns
        })
        
        # Maintain history size
        max_history = 100
        if len(self.emergence_history) > max_history:
            self.emergence_history.pop(0)
        if len(self.pattern_history) > max_history:
            self.pattern_history.pop(0)
    
    def get_emergence_score(self) -> float:
        """Get current emergence score."""
        return self.emergence_score
    
    def get_emergence_report(self) -> Dict[str, Any]:
        """
        Get comprehensive emergence report.
        
        Returns:
            dict: Detailed emergence analysis
        """
        return {
            "current_emergence_score": self.emergence_score,
            "metrics": {
                "complexity": self.complexity_measure,
                "coherence": self.coherence_measure,
                "diversity": self.diversity_measure
            },
            "trends": self._analyze_trends(),
            "detected_patterns": self.detected_patterns,
            "recent_patterns": self.pattern_history[-5:] if self.pattern_history else [],
            "system_state": {
                "agent_count": len(self.model.agents) if hasattr(self.model, 'agents') else 0,
                "step": self.model.steps,
                "stability": self._calculate_stability()
            }
        }
    
    def _analyze_trends(self) -> Dict[str, Any]:
        """
        Analyze trends in emergence metrics.
        
        Returns:
            dict: Trend analysis
        """
        if len(self.emergence_history) < 5:
            return {"insufficient_data": True}
        
        recent_scores = [h["emergence_score"] for h in self.emergence_history[-10:]]
        
        # Calculate trend direction
        if len(recent_scores) > 1:
            trend = np.polyfit(range(len(recent_scores)), recent_scores, 1)[0]
        else:
            trend = 0.0
        
        return {
            "emergence_trend": float(trend),
            "recent_average": float(np.mean(recent_scores)),
            "volatility": float(np.std(recent_scores)),
            "direction": "increasing" if trend > 0.01 else "decreasing" if trend < -0.01 else "stable"
        }
    
    def _calculate_stability(self) -> float:
        """
        Calculate system stability based on metric consistency.
        
        Returns:
            float: Stability measure (0.0 to 1.0)
        """
        if len(self.emergence_history) < 3:
            return 0.5
        
        recent_scores = [h["emergence_score"] for h in self.emergence_history[-5:]]
        volatility = np.std(recent_scores)
        
        # Lower volatility = higher stability
        stability = 1.0 - float(min(1.0, float(volatility) * 2.0))
        return float(stability)
"""
Emergence tracking and metrics collection for the Neural Ecosystem.
Mesa 3.2.0 compatible implementation for monitoring system patterns.
"""

import numpy as np
from typing import Dict, List, Any, Optional


class EmergenceTracker:
    """
    Emergence Tracker for monitoring ecosystem patterns and emergent behaviors.
    
    Tracks patterns across agents and their interactions to identify
    emergent phenomena in the neural ecosystem.
    """
    
    def __init__(self, model):
        """
        Initialize emergence tracker.
        
        Args:
            model: The Mesa model instance
        """
        self.model = model
        self.initialized_at = model.steps if hasattr(model, 'steps') else 0
        
        # Emergence tracking
        self.emergence_patterns = []
        self.complexity_history = []
        self.interaction_networks = {}
        self.behavioral_clusters = {}
        
        # Metrics
        self.emergence_score = 0.0
        self.complexity_level = 0.0
        self.network_connectivity = 0.0
        self.behavioral_diversity = 0.0
        
        print("EmergenceTracker initialized - monitoring ecosystem patterns")
    
    def step(self):
        """Update emergence tracker for one simulation step."""
        if hasattr(self.model, 'agents') and len(self.model.agents) > 0:
            self._track_emergence_patterns()
            self._calculate_emergence_metrics()
    
    def _track_emergence_patterns(self):
        """Track emergence patterns across agents."""
        # Track agent interactions
        agent_count = len(self.model.agents)
        if agent_count < 2:
            return
        
        # Calculate interaction potential
        interactions = 0
        for agent in self.model.agents:
            if hasattr(agent, 'pos') and agent.pos:
                try:
                    neighbors = self.model.grid.get_neighbors(
                        agent.pos, moore=True, include_center=False
                    )
                    interactions += len(neighbors)
                except:
                    pass
        
        # Track behavioral diversity
        if hasattr(list(self.model.agents)[0], 'neurochemical_system'):
            self._track_behavioral_diversity()
        
        # Record patterns
        pattern_record = {
            "timestamp": self.model.steps,
            "agent_count": agent_count,
            "interactions": interactions,
            "behavioral_diversity": self.behavioral_diversity
        }
        
        self.emergence_patterns.append(pattern_record)
        
        # Limit history size
        if len(self.emergence_patterns) > 200:
            self.emergence_patterns.pop(0)
    
    def _track_behavioral_diversity(self):
        """Track diversity in agent behaviors."""
        if not self.model.agents:
            self.behavioral_diversity = 0.0
            return
        
        # Collect chemical states
        chemical_states = []
        for agent in self.model.agents:
            if hasattr(agent, 'neurochemical_system'):
                chemicals = agent.neurochemical_system.chemicals
                state_vector = [
                    chemicals.get("contentment", 0.5),
                    chemicals.get("curiosity", 0.5),
                    chemicals.get("empathy", 0.5),
                    chemicals.get("courage", 0.5)
                ]
                chemical_states.append(state_vector)
        
        if chemical_states:
            # Calculate variance as measure of diversity
            state_array = np.array(chemical_states)
            variance = np.mean(np.var(state_array, axis=0))
            self.behavioral_diversity = min(1.0, variance * 4.0)  # Scale to 0-1
        else:
            self.behavioral_diversity = 0.0
    
    def _calculate_emergence_metrics(self):
        """Calculate overall emergence metrics."""
        if len(self.emergence_patterns) < 2:
            self.emergence_score = 0.0
            return
        
        # Calculate complexity based on recent patterns
        recent_patterns = self.emergence_patterns[-10:]
        
        # Interaction complexity
        interaction_values = [p["interactions"] for p in recent_patterns]
        interaction_growth = 0.0
        if len(interaction_values) > 1:
            interaction_growth = (interaction_values[-1] - interaction_values[0]) / max(1, interaction_values[0])
        
        # Behavioral complexity
        behavioral_complexity = self.behavioral_diversity
        
        # Network growth
        agent_counts = [p["agent_count"] for p in recent_patterns]
        network_stability = 1.0 if len(set(agent_counts)) == 1 else 0.5
        
        # Combine metrics
        self.emergence_score = np.clip(
            (behavioral_complexity * 0.4 + 
             min(1.0, abs(interaction_growth)) * 0.4 + 
             network_stability * 0.2), 
            0.0, 1.0
        )
        
        self.complexity_level = behavioral_complexity
    
    def get_emergence_score(self) -> float:
        """Get current emergence score."""
        return self.emergence_score
    
    def get_complexity_level(self) -> float:
        """Get current complexity level."""
        return self.complexity_level
    
    def get_emergence_report(self) -> Dict[str, Any]:
        """Get comprehensive emergence report."""
        return {
            "emergence_score": self.emergence_score,
            "complexity_level": self.complexity_level,
            "behavioral_diversity": self.behavioral_diversity,
            "network_connectivity": self.network_connectivity,
            "patterns_tracked": len(self.emergence_patterns),
            "tracking_duration": self.model.steps - self.initialized_at
        }
