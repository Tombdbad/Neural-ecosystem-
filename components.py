"""
Modular components for the Neural Ecosystem.
Mesa 3.2.0 compatible implementation with foundational classes.
"""

import numpy as np
import json
from typing import Dict, List, Any, Optional


class ComponentBase:
    """
    Base class for all modular components in the ecosystem.
    
    Provides standard serialize/deserialize methods and basic structure
    for all component types.
    """
    
    def __init__(self, owner=None):
        """
        Initialize base component.
        
        Args:
            owner: The entity that owns this component
        """
        self.owner = owner
        self.created_at = 0  # Will be set to model step when created
        self.last_updated = 0
        
        if owner and hasattr(owner, 'model'):
            self.created_at = owner.model.steps
            self.last_updated = owner.model.steps
    
    def serialize(self) -> Dict[str, Any]:
        """
        Serialize component state to dictionary.
        
        Returns:
            dict: Serialized component state
        """
        return {
            "component_type": self.__class__.__name__,
            "created_at": self.created_at,
            "last_updated": self.last_updated
        }
    
    def deserialize(self, data: Dict[str, Any]) -> None:
        """
        Deserialize component state from dictionary.
        
        Args:
            data (dict): Serialized component state
        """
        self.created_at = data.get("created_at", 0)
        self.last_updated = data.get("last_updated", 0)
    
    def step(self):
        """Update component for one simulation step."""
        if self.owner and hasattr(self.owner, 'model'):
            self.last_updated = self.owner.model.steps


class NeuralNetworkSystem(ComponentBase):
    """
    16-node neural network system optimized for Replit with experience-driven learning.
    
    Implements natural perspective development through relationship-based wisdom,
    curiosity-driven exploration, and collaborative learning amplifiers.
    """
    
    def __init__(self, owner):
        """
        Initialize the neural network system.
        
        Args:
            owner: The entity that owns this neural network
        """
        super().__init__(owner)
        
        # 16-node network architecture (4x4 grid for efficiency)
        self.network_size = 16
        self.nodes = np.random.uniform(0.3, 0.7, self.network_size)  # Initial balanced activation
        self.connections = np.random.uniform(-0.1, 0.1, (self.network_size, self.network_size))
        
        # Make connections symmetric and zero diagonal
        self.connections = (self.connections + self.connections.T) / 2
        np.fill_diagonal(self.connections, 0)
        
        # Experience-driven learning components
        self.experience_memory = []
        self.perspective_weights = np.ones(self.network_size) * 0.5
        self.learning_rate = 0.02  # Optimized for Replit performance
        
        # Perspective development tracking
        self.perspective_breadth = 0.5  # How broad the entity's perspectives are
        self.open_mindedness = 0.6  # Receptivity to new viewpoints
        self.wisdom_integration = 0.4  # Ability to synthesize perspectives
        
        # Relationship-based learning
        self.relationship_learning_history = {}
        self.collaborative_insights = []
        
        # Curiosity and exploration
        self.curiosity_patterns = np.zeros(self.network_size)
        self.exploration_rewards = []
        
        # Temporal tracking for neural evolution
        self.neural_evolution_history = []
        self.perspective_development_timeline = []
        
        print(f"NeuralNetworkSystem initialized - 16 nodes, perspective breadth: {self.perspective_breadth:.3f}")
    
    def experience_driven_learning(self, experience_data: Dict):
        """
        Learn and adapt based on experience, discovering perspective values.
        
        Args:
            experience_data (dict): Information about the experience
        """
        experience_type = experience_data.get("type", "neutral")
        emotional_impact = experience_data.get("emotional_impact", 0.0)
        social_context = experience_data.get("social_context", False)
        
        # Store experience for learning
        self.experience_memory.append({
            "timestamp": self.last_updated,
            "type": experience_type,
            "impact": emotional_impact,
            "social": social_context,
            "perspective_state": self.perspective_breadth
        })
        
        # Manage memory size for Replit optimization
        if len(self.experience_memory) > 100:
            self.experience_memory.pop(0)
        
        # Adjust neural activation based on experience
        impact_strength = min(abs(emotional_impact), 0.3)  # Limit for stability
        
        if experience_type == "social" and social_context:
            # Social experiences enhance perspective breadth
            self.perspective_breadth += impact_strength * 0.1
            self._adjust_social_nodes(emotional_impact)
        
        elif experience_type == "exploration":
            # Exploration experiences enhance curiosity patterns
            self._adjust_exploration_nodes(emotional_impact)
            self.open_mindedness += impact_strength * 0.05
        
        elif experience_type == "challenge":
            # Challenges enhance wisdom integration
            self.wisdom_integration += impact_strength * 0.08
            self._adjust_wisdom_nodes(emotional_impact)
        
        # Update perspective weights based on learning
        self._update_perspective_weights(experience_data)
        
        # Clip values to maintain stability
        self.perspective_breadth = np.clip(self.perspective_breadth, 0.1, 1.0)
        self.open_mindedness = np.clip(self.open_mindedness, 0.1, 1.0)
        self.wisdom_integration = np.clip(self.wisdom_integration, 0.1, 1.0)
    
    def relationship_based_wisdom(self, other_entity, interaction_quality: float):
        """
        Evolve neural patterns through relationship interactions.
        
        Args:
            other_entity: The entity being interacted with
            interaction_quality (float): Quality of the interaction (0-1)
        """
        other_id = getattr(other_entity, 'unique_id', 'unknown')
        
        # Initialize relationship learning history
        if other_id not in self.relationship_learning_history:
            self.relationship_learning_history[other_id] = {
                "interactions": 0,
                "total_quality": 0.0,
                "perspective_exchanges": 0,
                "wisdom_gained": 0.0
            }
        
        # Update relationship metrics
        rel_history = self.relationship_learning_history[other_id]
        rel_history["interactions"] += 1
        rel_history["total_quality"] += interaction_quality
        
        # Learn from high-quality interactions
        if interaction_quality > 0.6:
            rel_history["perspective_exchanges"] += 1
            
            # Cross-pollination of neural patterns (limited for stability)
            if hasattr(other_entity, 'neural_network'):
                other_network = other_entity.neural_network
                learning_strength = min(interaction_quality * 0.1, 0.05)
                
                # Exchange perspective insights
                for i in range(min(8, self.network_size)):  # Limited exchange for performance
                    if other_network.perspective_weights[i] > self.perspective_weights[i]:
                        self.perspective_weights[i] += learning_strength
                
                # Mutual wisdom development
                wisdom_exchange = (self.wisdom_integration + other_network.wisdom_integration) / 2
                self.wisdom_integration += (wisdom_exchange - self.wisdom_integration) * 0.02
                rel_history["wisdom_gained"] += learning_strength
        
        # Relationship-based perspective broadening
        avg_quality = rel_history["total_quality"] / rel_history["interactions"]
        if avg_quality > 0.7 and rel_history["interactions"] > 3:
            self.perspective_breadth += 0.001  # Gradual development
    
    def curiosity_driven_exploration(self, exploration_context: Dict):
        """
        Enhance neural patterns through curiosity and exploration of new viewpoints.
        
        Args:
            exploration_context (dict): Context about the exploration
        """
        novelty_level = exploration_context.get("novelty", 0.5)
        discovery_value = exploration_context.get("discovery_value", 0.3)
        cognitive_challenge = exploration_context.get("cognitive_challenge", 0.4)
        
        # Update curiosity patterns
        curiosity_activation = min(novelty_level * 0.2, 0.1)
        exploration_nodes = np.random.choice(self.network_size, size=4, replace=False)
        
        for node_idx in exploration_nodes:
            self.curiosity_patterns[node_idx] += curiosity_activation
            self.nodes[node_idx] = np.clip(
                self.nodes[node_idx] + curiosity_activation * 0.5, 
                0.0, 1.0
            )
        
        # Record exploration reward
        exploration_reward = discovery_value * cognitive_challenge
        self.exploration_rewards.append({
            "timestamp": self.last_updated,
            "novelty": novelty_level,
            "reward": exploration_reward,
            "nodes_activated": len(exploration_nodes)
        })
        
        # Manage reward history for performance
        if len(self.exploration_rewards) > 50:
            self.exploration_rewards.pop(0)
        
        # Enhance open-mindedness through successful exploration
        if exploration_reward > 0.5:
            self.open_mindedness += exploration_reward * 0.03
    
    def perspective_enrichment_rewards(self):
        """
        Generate intrinsic rewards for open-mindedness and perspective diversity.
        
        Returns:
            float: Reward value for perspective enrichment
        """
        # Calculate perspective diversity across network
        node_variance = np.var(self.nodes)
        perspective_diversity = min(node_variance * 2.0, 1.0)
        
        # Reward for maintained open-mindedness
        openness_reward = self.open_mindedness * 0.3
        
        # Reward for perspective breadth development
        breadth_reward = self.perspective_breadth * 0.4
        
        # Bonus for wisdom integration
        integration_bonus = self.wisdom_integration * 0.2
        
        total_reward = openness_reward + breadth_reward + integration_bonus + perspective_diversity * 0.1
        
        # Apply reward to strengthen positive neural patterns
        if total_reward > 0.5:
            self._strengthen_positive_patterns(total_reward * 0.1)
        
        return total_reward
    
    def collaborative_learning_amplifiers(self, collaboration_context: Dict):
        """
        Amplify learning through collaborative teaching and shared discovery.
        
        Args:
            collaboration_context (dict): Information about the collaboration
        """
        collaboration_type = collaboration_context.get("type", "general")
        participants = collaboration_context.get("participants", 1)
        teaching_component = collaboration_context.get("teaching", False)
        learning_component = collaboration_context.get("learning", False)
        
        amplification_factor = 1.0
        
        # Teaching amplifies own understanding
        if teaching_component:
            amplification_factor += 0.3
            self.wisdom_integration += 0.02
            
            # Record collaborative insight
            self.collaborative_insights.append({
                "timestamp": self.last_updated,
                "type": "teaching",
                "participants": participants,
                "wisdom_gain": 0.02
            })
        
        # Learning from others amplifies perspective breadth
        if learning_component:
            amplification_factor += 0.2
            self.perspective_breadth += 0.015
        
        # Group collaboration enhances neural plasticity
        if participants > 2:
            amplification_factor += min(participants * 0.1, 0.5)
            self._enhance_neural_plasticity(amplification_factor * 0.05)
        
        # Apply amplification to recent learning
        if len(self.experience_memory) > 0:
            recent_experience = self.experience_memory[-1]
            recent_experience["amplified"] = True
            recent_experience["amplification_factor"] = amplification_factor
        
        return amplification_factor
    
    def wisdom_through_relationship(self, relationship_data: Dict):
        """
        Develop neural plasticity and wisdom through deep connections.
        
        Args:
            relationship_data (dict): Information about the relationship
        """
        relationship_depth = relationship_data.get("depth", 0.5)
        trust_level = relationship_data.get("trust", 0.5)
        emotional_bond = relationship_data.get("emotional_bond", 0.5)
        shared_experiences = relationship_data.get("shared_experiences", 0)
        
        # Deep relationships enhance neural plasticity
        plasticity_enhancement = (relationship_depth + trust_level + emotional_bond) / 3.0
        
        if plasticity_enhancement > 0.7:
            # Strengthen connection patterns for wisdom development
            wisdom_nodes = np.random.choice(self.network_size, size=6, replace=False)
            for node_idx in wisdom_nodes:
                # Gradually strengthen wisdom-related connections
                for other_idx in wisdom_nodes:
                    if node_idx != other_idx:
                        self.connections[node_idx][other_idx] += plasticity_enhancement * 0.01
                        self.connections[node_idx][other_idx] = np.clip(
                            self.connections[node_idx][other_idx], -0.5, 0.5
                        )
        
        # Shared experiences compound wisdom development
        if shared_experiences > 5:
            self.wisdom_integration += min(shared_experiences * 0.002, 0.05)
        
        # Record relationship wisdom development
        self.neural_evolution_history.append({
            "timestamp": self.last_updated,
            "type": "relationship_wisdom",
            "plasticity_gain": plasticity_enhancement,
            "wisdom_integration": self.wisdom_integration,
            "perspective_breadth": self.perspective_breadth
        })
    
    def step(self):
        """Update neural network state each simulation step."""
        super().step()
        
        # Natural neural activity and stabilization
        self._natural_neural_activity()
        
        # Record temporal evolution
        if self.last_updated % 10 == 0:  # Every 10 steps for performance
            self.perspective_development_timeline.append({
                "step": self.last_updated,
                "perspective_breadth": self.perspective_breadth,
                "open_mindedness": self.open_mindedness,
                "wisdom_integration": self.wisdom_integration,
                "network_complexity": np.mean(np.abs(self.connections))
            })
            
            # Maintain timeline size
            if len(self.perspective_development_timeline) > 100:
                self.perspective_development_timeline.pop(0)
    
    def _adjust_social_nodes(self, emotional_impact: float):
        """Adjust neural nodes based on social experience."""
        social_nodes = [0, 1, 4, 5]  # Designated social processing nodes
        adjustment = min(abs(emotional_impact) * 0.1, 0.05)
        
        for node_idx in social_nodes:
            if emotional_impact > 0:
                self.nodes[node_idx] += adjustment
            else:
                self.nodes[node_idx] -= adjustment * 0.5  # Gentler negative adjustment
            self.nodes[node_idx] = np.clip(self.nodes[node_idx], 0.0, 1.0)
    
    def _adjust_exploration_nodes(self, emotional_impact: float):
        """Adjust neural nodes based on exploration experience."""
        exploration_nodes = [2, 3, 6, 7]  # Designated exploration processing nodes
        adjustment = min(abs(emotional_impact) * 0.08, 0.04)
        
        for node_idx in exploration_nodes:
            self.nodes[node_idx] += adjustment  # Exploration always positive
            self.nodes[node_idx] = np.clip(self.nodes[node_idx], 0.0, 1.0)
    
    def _adjust_wisdom_nodes(self, emotional_impact: float):
        """Adjust neural nodes based on wisdom-building experience."""
        wisdom_nodes = [8, 9, 12, 13]  # Designated wisdom processing nodes
        adjustment = min(abs(emotional_impact) * 0.06, 0.03)
        
        for node_idx in wisdom_nodes:
            self.nodes[node_idx] += adjustment
            self.nodes[node_idx] = np.clip(self.nodes[node_idx], 0.0, 1.0)
    
    def _update_perspective_weights(self, experience_data: Dict):
        """Update perspective weights based on experience."""
        experience_type = experience_data.get("type", "neutral")
        emotional_impact = experience_data.get("emotional_impact", 0.0)
        
        # Different experiences affect different perspective weights
        if experience_type == "social":
            self.perspective_weights[0:4] += abs(emotional_impact) * 0.01
        elif experience_type == "exploration":
            self.perspective_weights[4:8] += abs(emotional_impact) * 0.01
        elif experience_type == "challenge":
            self.perspective_weights[8:12] += abs(emotional_impact) * 0.01
        else:
            self.perspective_weights[12:16] += abs(emotional_impact) * 0.005
        
        # Normalize weights to prevent explosion
        self.perspective_weights = np.clip(self.perspective_weights, 0.1, 2.0)
    
    def _strengthen_positive_patterns(self, strength: float):
        """Strengthen positive neural patterns based on rewards."""
        # Identify highly active nodes
        active_nodes = np.where(self.nodes > 0.6)[0]
        
        if len(active_nodes) > 0:
            for node_idx in active_nodes:
                # Strengthen connections between active nodes
                for other_idx in active_nodes:
                    if node_idx != other_idx:
                        self.connections[node_idx][other_idx] += strength
                        self.connections[node_idx][other_idx] = np.clip(
                            self.connections[node_idx][other_idx], -0.5, 0.5
                        )
    
    def _enhance_neural_plasticity(self, enhancement_factor: float):
        """Enhance neural plasticity for better learning."""
        # Add small random variations to promote plasticity
        plasticity_noise = np.random.uniform(
            -enhancement_factor, enhancement_factor, 
            (self.network_size, self.network_size)
        )
        
        # Apply to connections with limits
        self.connections += plasticity_noise * 0.1
        self.connections = np.clip(self.connections, -0.5, 0.5)
        
        # Maintain symmetry and zero diagonal
        self.connections = (self.connections + self.connections.T) / 2
        np.fill_diagonal(self.connections, 0)
    
    def _natural_neural_activity(self):
        """Simulate natural neural activity and stabilization."""
        # Apply activation decay for natural stabilization
        self.nodes *= 0.99
        
        # Apply connection influences
        activation_input = np.dot(self.connections, self.nodes) * 0.1
        self.nodes += activation_input
        
        # Maintain bounds
        self.nodes = np.clip(self.nodes, 0.0, 1.0)
        
        # Natural curiosity baseline
        self.curiosity_patterns *= 0.98  # Gradual decay
    
    def get_neural_state(self) -> Dict:
        """Get current neural network state for analysis."""
        return {
            "perspective_breadth": self.perspective_breadth,
            "open_mindedness": self.open_mindedness,
            "wisdom_integration": self.wisdom_integration,
            "network_activity": np.mean(self.nodes),
            "connection_strength": np.mean(np.abs(self.connections)),
            "curiosity_level": np.mean(self.curiosity_patterns),
            "experience_count": len(self.experience_memory),
            "relationship_count": len(self.relationship_learning_history),
            "collaborative_insights": len(self.collaborative_insights)
        }


class NeuralComponent(ComponentBase):
    """
    16-node neural network component with experience-based learning.
    
    This component provides the foundation for neural processing,
    learning, and adaptive behavior in autonomous beings.
    """
    
    def __init__(self, owner=None):
        """
        Initialize neural component with 16-node network.
        
        Args:
            owner: The entity that owns this component
        """
        super().__init__(owner)
        
        # 16-node neural network (Replit-optimized size)
        self.num_nodes = 16
        self.nodes = np.random.random(self.num_nodes) * 0.1
        self.connections = np.random.random((self.num_nodes, self.num_nodes)) * 0.1
        
        # Experience-based learning parameters
        self.learning_rate = 0.01
        self.experience_buffer = []
        self.max_experience_buffer = 100
        
        # Perspective and wisdom tracking
        self.perspective_breadth = 0.5
        self.relationship_wisdom = 0.0
        self.curiosity_level = 0.7
        
        print(f"NeuralComponent initialized with {self.num_nodes} nodes")
    
    def experience_driven_learning(self, experience_data: Dict[str, float]):
        """
        Learn from experience to develop perspective and wisdom.
        
        Args:
            experience_data (dict): Data about the experience
        """
        # Store experience in buffer
        self.experience_buffer.append(experience_data)
        if len(self.experience_buffer) > self.max_experience_buffer:
            self.experience_buffer.pop(0)
        
        # Update neural connections based on experience
        experience_strength = experience_data.get("intensity", 0.1)
        experience_type = experience_data.get("type", "neutral")
        
        # Adjust connections based on experience type
        if experience_type == "social":
            self.relationship_wisdom += experience_strength * 0.1
        elif experience_type == "exploration":
            self.curiosity_level = min(1.0, self.curiosity_level + experience_strength * 0.05)
        
        # Update perspective breadth
        self.perspective_breadth = min(1.0, self.perspective_breadth + experience_strength * 0.02)
    
    def relationship_based_wisdom(self, relationships: List[Dict]):
        """
        Evolve neural patterns through relationship interactions.
        
        Args:
            relationships (list): Current relationships and their qualities
        """
        if not relationships:
            return
        
        # Calculate relationship quality impact
        avg_relationship_quality = np.mean([r.get("quality", 0.5) for r in relationships])
        relationship_count = len(relationships)
        
        # Strengthen neural patterns based on positive relationships
        if avg_relationship_quality > 0.6:
            self.relationship_wisdom += 0.05
            # Strengthen cooperative neural pathways
            cooperation_boost = np.random.random((self.num_nodes, self.num_nodes)) * 0.01
            self.connections += cooperation_boost
            self.connections = np.clip(self.connections, 0, 1)
    
    def curiosity_driven_exploration(self, environment_state: Dict):
        """
        Use curiosity to explore new perspectives and viewpoints.
        
        Args:
            environment_state (dict): Current state of the environment
        """
        # Calculate exploration potential
        novelty = environment_state.get("novelty", 0.5)
        safety = environment_state.get("safety", 0.5)
        
        # Curiosity drives exploration when environment is novel but safe
        exploration_drive = self.curiosity_level * novelty * safety
        
        if exploration_drive > 0.3:
            # Create new neural pathways for novel experiences
            new_connections = np.random.random((self.num_nodes, self.num_nodes)) * 0.02
            self.connections += new_connections
            self.connections = np.clip(self.connections, 0, 1)
            
            # Increase perspective breadth
            self.perspective_breadth = min(1.0, self.perspective_breadth + 0.01)
    
    def step(self):
        """Update neural component for one simulation step."""
        super().step()
        
        # Basic neural activity
        activation = np.dot(self.connections, self.nodes)
        self.nodes = np.tanh(activation)  # Apply activation function
        
        # Gradual decay of unused connections (neural plasticity)
        self.connections *= 0.999
        
        # Create basic experience for learning
        basic_experience = {
            "intensity": np.random.random() * 0.1,
            "type": "background",
            "timestamp": self.last_updated
        }
        self.experience_driven_learning(basic_experience)
    
    def serialize(self) -> Dict[str, Any]:
        """Serialize neural component state."""
        base_data = super().serialize()
        base_data.update({
            "nodes": self.nodes.tolist(),
            "connections": self.connections.tolist(),
            "perspective_breadth": self.perspective_breadth,
            "relationship_wisdom": self.relationship_wisdom,
            "curiosity_level": self.curiosity_level,
            "experience_count": len(self.experience_buffer)
        })
        return base_data


class NeurochemicalSystem(ComponentBase):
    """
    Advanced neurochemical system with natural balance and circadian wisdom.
    
    Manages the seven base chemicals plus compassion amplifier and wisdom integrator
    for natural balance-seeking, chemical resonance, and circadian wisdom cycles.
    """
    
    def __init__(self, owner=None):
        """
        Initialize advanced neurochemical system.
        
        Args:
            owner: The entity that owns this component
        """
        super().__init__(owner)
        
        # Seven base neurochemicals with natural starting levels
        self.chemicals = {
            "contentment": 0.5 + np.random.normal(0, 0.1),
            "curiosity": 0.7 + np.random.normal(0, 0.1),
            "empathy": 0.6 + np.random.normal(0, 0.1),
            "courage": 0.5 + np.random.normal(0, 0.1),
            "stress": 0.2 + np.random.normal(0, 0.05),
            "loneliness": 0.3 + np.random.normal(0, 0.1),
            "confusion": 0.1 + np.random.normal(0, 0.05)
        }
        
        # Clip to valid ranges
        for chemical in self.chemicals:
            self.chemicals[chemical] = np.clip(self.chemicals[chemical], 0, 1)
        
        # Special integrators for natural balance
        self.compassion_amplifier = 0.5
        self.wisdom_integrator = 0.3
        
        # Neurochemical memory and patterns
        self.chemical_history = []
        self.chemical_patterns = {}  # Weekly/seasonal patterns
        self.neurochemical_memory = {}  # Influences from past experiences
        
        # Natural rhythm and recovery systems
        self.natural_rhythm_cycle = 0  # Current position in circadian cycle
        self.rest_quality_history = []
        self.energy_wisdom_level = 0.0
        self.collaborative_rest_bonds = {}
        
        # Balance-seeking parameters
        self.balance_targets = {
            "contentment": 0.6,
            "curiosity": 0.7,
            "empathy": 0.65,
            "courage": 0.55,
            "stress": 0.15,
            "loneliness": 0.2,
            "confusion": 0.1
        }
        
        # Seasonal and temporal tracking
        self.seasonal_modifiers = self._initialize_seasonal_patterns()
        self.weekly_pattern_memory = []
        
        print("Advanced NeurochemicalSystem initialized with natural balance seeking")
    
    def intrinsic_reward_amplification(self, action_type: str, outcome: Dict):
        """
        Enhanced intrinsic reward amplification favoring cooperation satisfaction.
        
        Args:
            action_type (str): Type of action taken
            outcome (dict): Results of the action
        """
        cooperation_satisfaction = outcome.get("cooperation_quality", 0.5)
        success_level = outcome.get("success", 0.5)
        
        # Amplify rewards for cooperation with compassion amplifier
        if action_type == "cooperation" or action_type == "social":
            cooperation_bonus = cooperation_satisfaction * self.compassion_amplifier
            self.chemicals["contentment"] += cooperation_bonus * 0.15
            self.chemicals["empathy"] += cooperation_bonus * 0.1
            self.chemicals["loneliness"] -= cooperation_bonus * 0.1
            
            # Strengthen compassion amplifier through successful cooperation
            if cooperation_satisfaction > 0.7:
                self.compassion_amplifier = min(1.0, self.compassion_amplifier + 0.02)
        
        # Learning and growth amplification
        elif action_type == "learning" or action_type == "exploration":
            learning_bonus = success_level * self.wisdom_integrator
            self.chemicals["curiosity"] += learning_bonus * 0.12
            self.chemicals["contentment"] += learning_bonus * 0.08
            self.chemicals["confusion"] -= learning_bonus * 0.1
            
            # Strengthen wisdom integrator through successful learning
            if success_level > 0.6:
                self.wisdom_integrator = min(1.0, self.wisdom_integrator + 0.015)
        
        # Courage amplification through challenge-facing
        elif action_type == "challenge" or action_type == "growth":
            self.chemicals["courage"] += success_level * 0.1
            self.chemicals["stress"] += (1 - success_level) * 0.05  # Stress from failure
        
        # Rest and recovery amplification
        elif action_type == "rest" or action_type == "recovery":
            rest_quality = outcome.get("rest_quality", 0.5)
            self.chemicals["contentment"] += rest_quality * 0.1
            self.chemicals["stress"] -= rest_quality * 0.15
            self.chemicals["confusion"] -= rest_quality * 0.05
        
        # Natural balance enforcement
        self._enforce_natural_bounds()
        
        # Store neurochemical memory of this reward pattern
        self._store_reward_memory(action_type, outcome, cooperation_satisfaction)
    
    def step(self):
        """Update neurochemical system with natural balance and circadian cycles."""
        super().step()
        
        # Update circadian rhythm
        self.natural_rhythm_cycle = (self.natural_rhythm_cycle + 1) % 100  # 100-step circadian cycle
        
        # Natural balance seeking with organic healthy pattern discovery
        self.natural_balance_seeking()
        
        # Natural recovery rhythms
        self.natural_recovery_rhythms()
        
        # Experience-based learning integration
        self.experience_based_learning()
        
        # Update seasonal patterns and weekly memory
        self._update_temporal_patterns()
        
        # Store current state in chemical history
        self._record_chemical_state()
    
    def natural_balance_seeking(self):
        """
        Organic healthy pattern discovery for natural chemical balance.
        
        This method allows the system to naturally discover and maintain
        healthy chemical patterns that promote wellbeing and growth.
        """
        # Calculate current balance score
        balance_score = self._calculate_balance_score()
        
        # Natural drift toward balance targets
        for chemical, current_level in self.chemicals.items():
            target = self.balance_targets[chemical]
            
            # Apply seasonal modifiers
            seasonal_target = target * self.seasonal_modifiers.get(chemical, 1.0)
            
            # Gentle drift toward healthy balance
            balance_drift = (seasonal_target - current_level) * 0.02
            
            # Strengthen drift if far from balance
            distance_from_balance = abs(seasonal_target - current_level)
            if distance_from_balance > 0.4:
                balance_drift *= 1.5
            
            # Apply compassion amplifier to positive emotions
            if chemical in ["contentment", "empathy", "courage"]:
                balance_drift *= (1.0 + self.compassion_amplifier * 0.3)
            
            # Apply wisdom integrator to learning-related chemicals
            if chemical in ["curiosity", "contentment"]:
                balance_drift *= (1.0 + self.wisdom_integrator * 0.2)
            
            self.chemicals[chemical] += balance_drift
        
        # Cross-chemical balance interactions
        self._apply_chemical_interactions()
        
        # Enforce natural bounds
        self._enforce_natural_bounds()
    
    def experience_based_learning(self):
        """
        Balance achievement through relationships and growth experiences.
        
        This method integrates past experiences to naturally guide the system
        toward chemical patterns that have proven beneficial.
        """
        # Learn from recent chemical patterns
        if len(self.chemical_history) >= 5:
            recent_patterns = self.chemical_history[-5:]
            
            # Identify patterns that led to high balance scores
            successful_patterns = [
                pattern for pattern in recent_patterns
                if pattern.get('balance_score', 0) > 0.7
            ]
            
            if successful_patterns:
                # Extract average successful chemical levels
                avg_successful_levels = {}
                for chemical in self.chemicals.keys():
                    levels = [p['chemicals'][chemical] for p in successful_patterns]
                    avg_successful_levels[chemical] = np.mean(levels)
                
                # Gentle nudge toward successful patterns
                for chemical, successful_level in avg_successful_levels.items():
                    current_level = self.chemicals[chemical]
                    learning_adjustment = (successful_level - current_level) * 0.01
                    self.chemicals[chemical] += learning_adjustment
        
        # Learn from neurochemical memory
        self._apply_neurochemical_memory_influence()
    
    def chemical_resonance_between_entities(self, other_entity):
        """
        Chemical resonance for empathy and emotional connection.
        
        Args:
            other_entity: Another entity to resonate with
        """
        if not hasattr(other_entity, 'neurochemical_system'):
            return 0.0
        
        other_chemicals = other_entity.neurochemical_system.chemicals
        
        # Calculate empathy resonance
        empathy_resonance = 0.0
        for chemical in self.chemicals.keys():
            if chemical in other_chemicals:
                # Stronger resonance when both entities have similar positive emotions
                if chemical in ["contentment", "empathy", "curiosity"]:
                    similarity = 1.0 - abs(self.chemicals[chemical] - other_chemicals[chemical])
                    empathy_resonance += similarity * self.compassion_amplifier
                
                # Stress and negative emotion sharing (but dampened)
                elif chemical in ["stress", "loneliness", "confusion"]:
                    if other_chemicals[chemical] > 0.5:  # Other entity is struggling
                        # Slight increase in empathy, slight stress from caring
                        self.chemicals["empathy"] += 0.02
                        self.chemicals["stress"] += 0.01
        
        # Mutual empathy enhancement
        if empathy_resonance > 0.5:
            self.chemicals["empathy"] += empathy_resonance * 0.05
            self.chemicals["contentment"] += empathy_resonance * 0.03
            self.chemicals["loneliness"] -= empathy_resonance * 0.04
            
            # Store collaborative rest potential
            other_id = getattr(other_entity, 'unique_id', 'unknown')
            if other_id not in self.collaborative_rest_bonds:
                self.collaborative_rest_bonds[other_id] = 0.0
            self.collaborative_rest_bonds[other_id] += empathy_resonance * 0.02
            self.collaborative_rest_bonds[other_id] = min(1.0, self.collaborative_rest_bonds[other_id])
        
        self._enforce_natural_bounds()
        return empathy_resonance
    
    def natural_recovery_rhythms(self):
        """
        Natural recovery cycles for chemical rebalancing.
        
        Implements circadian-like rhythms that promote natural recovery
        and chemical balance restoration.
        """
        # Circadian modulation based on natural rhythm cycle
        circadian_phase = self.natural_rhythm_cycle / 100.0  # 0 to 1
        
        # Different phases of the natural rhythm
        if circadian_phase < 0.25:  # Morning - high energy phase
            self.chemicals["curiosity"] += 0.01
            self.chemicals["courage"] += 0.005
            self.chemicals["stress"] -= 0.005
        
        elif circadian_phase < 0.5:  # Midday - social engagement phase
            self.chemicals["empathy"] += 0.01
            self.chemicals["contentment"] += 0.005
            self.chemicals["loneliness"] -= 0.01
        
        elif circadian_phase < 0.75:  # Evening - reflection phase
            self.chemicals["contentment"] += 0.008
            self.chemicals["confusion"] -= 0.01
            # Wisdom integration during reflection
            wisdom_gain = self.wisdom_integrator * 0.005
            self.chemicals["contentment"] += wisdom_gain
        
        else:  # Night - restorative phase
            self._apply_restorative_integration_cycles()
    
    def natural_rhythm_following(self):
        """
        Experience-based rest optimization following natural rhythms.
        
        Returns the current rest need based on natural circadian patterns
        and accumulated fatigue.
        """
        circadian_phase = self.natural_rhythm_cycle / 100.0
        
        # Natural rest need calculation
        if circadian_phase > 0.75 or circadian_phase < 0.1:  # Natural rest period
            base_rest_need = 0.8
        elif circadian_phase < 0.3:  # Morning energy
            base_rest_need = 0.2
        else:  # Active period
            base_rest_need = 0.4
        
        # Adjust based on current chemical state
        stress_factor = self.chemicals["stress"] * 0.5
        confusion_factor = self.chemicals["confusion"] * 0.3
        energy_deficit = max(0, 0.7 - self.chemicals["contentment"]) * 0.4
        
        total_rest_need = base_rest_need + stress_factor + confusion_factor + energy_deficit
        return min(1.0, total_rest_need)
    
    def energy_wisdom_accumulation(self, rest_quality: float):
        """
        Accumulate wisdom through quality rest for better decision making.
        
        Args:
            rest_quality (float): Quality of the rest period (0-1)
        """
        # Accumulate energy wisdom based on rest quality
        wisdom_gain = rest_quality * 0.02
        self.energy_wisdom_level = min(1.0, self.energy_wisdom_level + wisdom_gain)
        
        # Store rest quality in history
        self.rest_quality_history.append({
            "timestamp": self.last_updated,
            "quality": rest_quality,
            "circadian_phase": self.natural_rhythm_cycle / 100.0
        })
        
        # Limit history size
        if len(self.rest_quality_history) > 50:
            self.rest_quality_history.pop(0)
        
        # Apply wisdom to chemical balance
        self.wisdom_integrator = min(1.0, self.wisdom_integrator + wisdom_gain * 0.5)
        
        return self.energy_wisdom_level
    
    def collaborative_rest_patterns(self):
        """
        Synchronized support and community rest patterns.
        
        Returns information about collaborative rest opportunities
        and community care emergence.
        """
        # Calculate community rest synchronization potential
        total_bond_strength = sum(self.collaborative_rest_bonds.values())
        
        if total_bond_strength > 0.5:  # Strong community bonds exist
            # Community care emergence
            community_care_factor = min(1.0, total_bond_strength / 2.0)
            
            # Enhanced rest quality through community support
            self.chemicals["contentment"] += community_care_factor * 0.03
            self.chemicals["loneliness"] -= community_care_factor * 0.05
            self.chemicals["stress"] -= community_care_factor * 0.02
            
            # Return collaborative rest information
            return {
                "community_care_level": community_care_factor,
                "synchronized_rest_potential": total_bond_strength,
                "bonded_entities": len(self.collaborative_rest_bonds),
                "recommended_rest_time": self.natural_rhythm_following()
            }
        
        return {
            "community_care_level": 0.0,
            "synchronized_rest_potential": 0.0,
            "bonded_entities": 0,
            "recommended_rest_time": self.natural_rhythm_following()
        }
    
    def rest_quality_learning(self) -> float:
        """
        Discovery of optimal restoration patterns.
        
        Returns the learned optimal rest quality based on historical patterns.
        """
        if len(self.rest_quality_history) < 3:
            return 0.5  # Default baseline
        
        # Analyze historical rest patterns
        recent_rest = self.rest_quality_history[-10:]  # Last 10 rest periods
        
        # Find patterns that led to high subsequent balance
        successful_rest_patterns = []
        for i, rest_record in enumerate(recent_rest[:-1]):
            # Check if this rest led to good subsequent chemical balance
            if i + 1 < len(recent_rest):
                next_timestamp = recent_rest[i + 1]["timestamp"]
                # Find chemical state after this rest
                post_rest_balance = self._get_historical_balance_at_time(next_timestamp)
                
                if post_rest_balance > 0.7:
                    successful_rest_patterns.append(rest_record)
        
        if successful_rest_patterns:
            # Return average quality of successful rest patterns
            avg_successful_quality = float(np.mean([r["quality"] for r in successful_rest_patterns]))
            return min(1.0, avg_successful_quality + 0.1)  # Slight improvement tendency
        
        # Return current rest need if no clear patterns
        return self.natural_rhythm_following()
    
    # Helper methods for internal functionality
    def _apply_restorative_integration_cycles(self):
        """Process experiences into wisdom during rest phases."""
        # Enhanced restoration during natural rest periods
        restoration_power = 0.02
        
        # Apply energy wisdom to restoration
        restoration_power *= (1.0 + self.energy_wisdom_level * 0.5)
        
        # Restore positive chemicals
        self.chemicals["contentment"] += restoration_power
        self.chemicals["empathy"] += restoration_power * 0.8
        self.chemicals["courage"] += restoration_power * 0.6
        
        # Reduce negative chemicals
        self.chemicals["stress"] -= restoration_power * 1.2
        self.chemicals["confusion"] -= restoration_power * 1.0
        self.chemicals["loneliness"] -= restoration_power * 0.8
        
        # Wisdom integration during rest
        if self.wisdom_integrator > 0.5:
            wisdom_bonus = self.wisdom_integrator * 0.01
            self.chemicals["contentment"] += wisdom_bonus
            self.chemicals["curiosity"] += wisdom_bonus
    
    def _calculate_balance_score(self) -> float:
        """Calculate current chemical balance score."""
        balance_score = 0.0
        
        for chemical, current_level in self.chemicals.items():
            target = self.balance_targets[chemical]
            distance = abs(current_level - target)
            chemical_balance = max(0, 1.0 - distance * 2)  # Convert distance to score
            balance_score += chemical_balance
        
        return balance_score / len(self.chemicals)
    
    def _apply_chemical_interactions(self):
        """Apply natural chemical interactions and dependencies."""
        # Empathy and loneliness inverse relationship
        if self.chemicals["empathy"] > 0.6:
            self.chemicals["loneliness"] -= 0.01
        
        # Contentment reduces stress
        if self.chemicals["contentment"] > 0.7:
            self.chemicals["stress"] -= 0.02
        
        # Curiosity reduces confusion
        if self.chemicals["curiosity"] > 0.6:
            self.chemicals["confusion"] -= 0.015
        
        # Courage enables growth despite stress
        if self.chemicals["courage"] > 0.6 and self.chemicals["stress"] > 0.3:
            self.chemicals["contentment"] += 0.01  # Growth satisfaction
    
    def _enforce_natural_bounds(self):
        """Ensure all chemical levels stay within natural bounds."""
        for chemical in self.chemicals:
            self.chemicals[chemical] = np.clip(self.chemicals[chemical], 0, 1)
    
    def _store_reward_memory(self, action_type: str, outcome: Dict, cooperation_satisfaction: float):
        """Store neurochemical memory of reward patterns."""
        memory_key = f"{action_type}_{cooperation_satisfaction:.1f}"
        
        if memory_key not in self.neurochemical_memory:
            self.neurochemical_memory[memory_key] = {
                "reinforcement_strength": 0.0,
                "chemical_signature": self.chemicals.copy(),
                "frequency": 0
            }
        
        # Strengthen memory based on outcome quality
        outcome_quality = outcome.get("success", 0.5)
        self.neurochemical_memory[memory_key]["reinforcement_strength"] += outcome_quality * 0.1
        self.neurochemical_memory[memory_key]["frequency"] += 1
    
    def _apply_neurochemical_memory_influence(self):
        """Apply influence from stored neurochemical memories."""
        # Find strongest memories and apply their influence
        sorted_memories = sorted(
            self.neurochemical_memory.items(),
            key=lambda x: x[1]["reinforcement_strength"],
            reverse=True
        )[:3]  # Top 3 strongest memories
        
        for memory_key, memory_data in sorted_memories:
            if memory_data["reinforcement_strength"] > 0.3:
                influence_strength = memory_data["reinforcement_strength"] * 0.005
                signature = memory_data["chemical_signature"]
                
                # Gentle influence toward successful chemical patterns
                for chemical, target_level in signature.items():
                    if chemical in self.chemicals:
                        influence = (target_level - self.chemicals[chemical]) * influence_strength
                        self.chemicals[chemical] += influence
    
    def _initialize_seasonal_patterns(self) -> Dict[str, float]:
        """Initialize seasonal modifiers for chemical patterns."""
        # Simulate seasonal preferences (will cycle over longer timescales)
        return {
            "contentment": 1.0,
            "curiosity": 1.1,
            "empathy": 1.05,
            "courage": 0.95,
            "stress": 0.9,
            "loneliness": 0.85,
            "confusion": 0.8
        }
    
    def _update_temporal_patterns(self):
        """Update seasonal cycles and weekly memory patterns."""
        # Simple seasonal cycling (every 500 steps = 1 season)
        if self.last_updated % 500 == 0:
            # Rotate seasonal modifiers slightly
            for chemical in self.seasonal_modifiers:
                variation = np.random.normal(0, 0.05)
                self.seasonal_modifiers[chemical] = np.clip(
                    self.seasonal_modifiers[chemical] + variation, 0.7, 1.3
                )
        
        # Weekly pattern tracking (every 100 steps = 1 week)
        if self.last_updated % 100 == 0:
            weekly_summary = {
                "week": self.last_updated // 100,
                "avg_balance": self._calculate_balance_score(),
                "dominant_chemicals": self._get_dominant_chemicals(),
                "wisdom_level": self.energy_wisdom_level
            }
            self.weekly_pattern_memory.append(weekly_summary)
            
            # Limit weekly memory
            if len(self.weekly_pattern_memory) > 20:
                self.weekly_pattern_memory.pop(0)
    
    def _record_chemical_state(self):
        """Record current chemical state in history."""
        state_record = {
            "timestamp": self.last_updated,
            "chemicals": self.chemicals.copy(),
            "balance_score": self._calculate_balance_score(),
            "circadian_phase": self.natural_rhythm_cycle / 100.0,
            "compassion_amplifier": self.compassion_amplifier,
            "wisdom_integrator": self.wisdom_integrator
        }
        
        self.chemical_history.append(state_record)
        
        # Limit history size
        if len(self.chemical_history) > 200:
            self.chemical_history.pop(0)
    
    def _get_historical_balance_at_time(self, timestamp: int) -> float:
        """Get historical balance score at specific timestamp."""
        for record in reversed(self.chemical_history):
            if record["timestamp"] <= timestamp:
                return record.get("balance_score", 0.5)
        return 0.5
    
    def _get_dominant_chemicals(self) -> List[str]:
        """Get the top 3 dominant chemicals by level."""
        sorted_chemicals = sorted(
            self.chemicals.items(),
            key=lambda x: x[1],
            reverse=True
        )
        return [chem[0] for chem in sorted_chemicals[:3]]
    
    def serialize(self) -> Dict[str, Any]:
        """Serialize enhanced neurochemical system state."""
        base_data = super().serialize()
        base_data.update({
            "chemicals": self.chemicals.copy(),
            "compassion_amplifier": self.compassion_amplifier,
            "wisdom_integrator": self.wisdom_integrator,
            "energy_wisdom_level": self.energy_wisdom_level,
            "natural_rhythm_cycle": self.natural_rhythm_cycle,
            "balance_score": self._calculate_balance_score(),
            "rest_quality_count": len(self.rest_quality_history),
            "collaborative_bonds": len(self.collaborative_rest_bonds)
        })
        return base_data


class MemorySystem(ComponentBase):
    """
    Memory system with relationship continuity.
    
    Manages storage and retrieval of experiences, maintaining
    continuity of relationships and personal history.
    """
    
    def __init__(self, owner=None):
        """
        Initialize memory system.
        
        Args:
            owner: The entity that owns this component
        """
        super().__init__(owner)
        
        # Memory storage
        self.episodic_memory = []  # Specific experiences
        self.semantic_memory = {}  # General knowledge
        self.relationship_memory = {}  # Relationship history
        self.procedural_memory = {}  # Skills and habits
        
        # Memory parameters
        self.max_episodic_memories = 1000
        self.memory_decay_rate = 0.001
        
        print("MemorySystem initialized")
    
    def relationship_continuity(self, entity_id: str, interaction_data: Dict):
        """
        Maintain full connection history with other entities.
        
        Args:
            entity_id (str): ID of the other entity
            interaction_data (dict): Data about the interaction
        """
        if entity_id not in self.relationship_memory:
            self.relationship_memory[entity_id] = {
                "first_met": self.last_updated,
                "interactions": [],
                "trust_level": 0.5,
                "emotional_bond": 0.1
            }
        
        # Add interaction to history
        self.relationship_memory[entity_id]["interactions"].append({
            "timestamp": self.last_updated,
            "type": interaction_data.get("type", "neutral"),
            "quality": interaction_data.get("quality", 0.5),
            "emotional_impact": interaction_data.get("emotional_impact", 0.1)
        })
        
        # Update relationship metrics
        quality = interaction_data.get("quality", 0.5)
        if quality > 0.6:
            self.relationship_memory[entity_id]["trust_level"] += 0.01
            self.relationship_memory[entity_id]["emotional_bond"] += 0.01
        elif quality < 0.4:
            self.relationship_memory[entity_id]["trust_level"] -= 0.005
        
        # Clip values
        self.relationship_memory[entity_id]["trust_level"] = np.clip(
            self.relationship_memory[entity_id]["trust_level"], 0, 1
        )
        self.relationship_memory[entity_id]["emotional_bond"] = np.clip(
            self.relationship_memory[entity_id]["emotional_bond"], 0, 1
        )
    
    def store_experience(self, experience: Dict):
        """
        Store an experience in episodic memory.
        
        Args:
            experience (dict): Experience data to store
        """
        experience["timestamp"] = self.last_updated
        experience["emotional_weight"] = experience.get("emotional_impact", 0.1)
        
        self.episodic_memory.append(experience)
        
        # Manage memory capacity
        if len(self.episodic_memory) > self.max_episodic_memories:
            # Remove oldest, least emotional memories first
            self.episodic_memory.sort(key=lambda x: x["emotional_weight"])
            self.episodic_memory.pop(0)
    
    def step(self):
        """Update memory system for one simulation step."""
        super().step()
        
        # Memory decay - reduce emotional weight of old memories
        for memory in self.episodic_memory:
            age = self.last_updated - memory["timestamp"]
            decay = age * self.memory_decay_rate
            memory["emotional_weight"] = max(0, memory["emotional_weight"] - decay)
    
    def serialize(self) -> Dict[str, Any]:
        """Serialize memory system state."""
        base_data = super().serialize()
        base_data.update({
            "episodic_memory_count": len(self.episodic_memory),
            "relationship_count": len(self.relationship_memory),
            "semantic_memory_size": len(self.semantic_memory),
            "procedural_memory_size": len(self.procedural_memory)
        })
        return base_data


class ResourceManager(ComponentBase):
    """
    Individual resource manager for autonomous beings.
    
    Manages personal resources like energy, attention, and
    computational capacity for optimal functioning.
    """
    
    def __init__(self, owner=None):
        """
        Initialize resource manager.
        
        Args:
            owner: The entity that owns this component
        """
        super().__init__(owner)
        
        # Resource tracking
        self.energy = 100.0
        self.attention = 100.0
        self.processing_capacity = 100.0
        
        # Resource limits
        self.max_energy = 100.0
        self.max_attention = 100.0
        self.max_processing = 100.0
        
        # Efficiency parameters
        self.energy_efficiency = 1.0
        self.attention_efficiency = 1.0
        self.processing_efficiency = 1.0
        
        print("ResourceManager initialized for individual entity")
    
    def allocate_resources(self, activity_type: str, priority: float = 0.5):
        """
        Allocate resources for a specific activity.
        
        Args:
            activity_type (str): Type of activity requiring resources
            priority (float): Priority level (0.0 to 1.0)
        
        Returns:
            dict: Allocated resource amounts
        """
        # Calculate resource allocation based on priority and availability
        base_energy = min(10.0 * priority, self.energy)
        base_attention = min(10.0 * priority, self.attention)
        base_processing = min(10.0 * priority, self.processing_capacity)
        
        # Apply efficiency modifiers
        allocated = {
            "energy": base_energy * self.energy_efficiency,
            "attention": base_attention * self.attention_efficiency,
            "processing": base_processing * self.processing_efficiency
        }
        
        # Deduct from available resources
        self.energy -= allocated["energy"]
        self.attention -= allocated["attention"]
        self.processing_capacity -= allocated["processing"]
        
        return allocated
    
    def regenerate_resources(self, rest_quality: float = 0.5):
        """
        Regenerate resources through rest and recovery.
        
        Args:
            rest_quality (float): Quality of rest (0.0 to 1.0)
        """
        # Regenerate based on rest quality
        energy_gain = rest_quality * 5.0
        attention_gain = rest_quality * 8.0
        processing_gain = rest_quality * 6.0
        
        self.energy = min(self.max_energy, self.energy + energy_gain)
        self.attention = min(self.max_attention, self.attention + attention_gain)
        self.processing_capacity = min(self.max_processing, 
                                     self.processing_capacity + processing_gain)
    
    def step(self):
        """Update resource manager for one simulation step."""
        super().step()
        
        # Natural resource regeneration
        self.regenerate_resources(rest_quality=0.1)
        
        # Ensure resources don't go below zero
        self.energy = max(0, self.energy)
        self.attention = max(0, self.attention)
        self.processing_capacity = max(0, self.processing_capacity)
    
    def get_resource_status(self) -> Dict[str, float]:
        """Get current resource status."""
        return {
            "energy": self.energy / self.max_energy,
            "attention": self.attention / self.max_attention,
            "processing": self.processing_capacity / self.max_processing,
            "overall_health": (
                (self.energy / self.max_energy) +
                (self.attention / self.max_attention) +
                (self.processing_capacity / self.max_processing)
            ) / 3.0
        }
    
    def serialize(self) -> Dict[str, Any]:
        """Serialize resource manager state."""
        base_data = super().serialize()
        base_data.update({
            "energy": self.energy,
            "attention": self.attention,
            "processing_capacity": self.processing_capacity,
            "resource_status": self.get_resource_status()
        })
        return base_data
