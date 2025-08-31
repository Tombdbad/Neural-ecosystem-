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

    def integrate_learning_insights(self, learning_insights):
        """
        Integrate learning insights from the social knowledge system.
        
        Args:
            learning_insights: Learning insights from the social knowledge keeper
        """
        if not learning_insights:
            return
        
        # Process relationship insights
        relationship_insights = learning_insights.get('relationship_insights', [])
        if relationship_insights:
            # Enhance empathy and social neural pathways
            self.perspective_breadth += 0.01
            self._adjust_social_nodes(0.2)
        
        # Process emotional insights
        emotional_insights = learning_insights.get('emotional_insights', [])
        if emotional_insights:
            # Strengthen emotional processing
            self.open_mindedness += 0.01
            
        # Process integrated insights
        integrated_insights = learning_insights.get('integrated_insights', [])
        if integrated_insights:
            # Enhance wisdom integration
            self.wisdom_integration += 0.005
            
        # Apply learning score influence
        learning_score = learning_insights.get('learning_score', 0.0)
        if learning_score > 0.5:
            self._strengthen_positive_patterns(learning_score * 0.05)

    def adapt_to_patterns(self, patterns):
        """
        Adapt neural network behavior based on recognized patterns.
        
        Args:
            patterns: Recognized patterns from the social knowledge keeper
        """
        if not patterns:
            return
            
        # Process emerging patterns
        emerging_patterns = patterns.get('emerging_patterns', [])
        for pattern in emerging_patterns:
            # Adapt to positive emerging patterns
            if "trust" in str(pattern).lower() or "cooperation" in str(pattern).lower():
                self.perspective_breadth += 0.005
                
        # Process stable patterns
        stable_patterns = patterns.get('stable_patterns', [])
        for pattern in stable_patterns:
            # Reinforce stable positive patterns
            if "communication" in str(pattern).lower() or "empathy" in str(pattern).lower():
                self.wisdom_integration += 0.003
                
        # Process declining patterns
        declining_patterns = patterns.get('declining_patterns', [])
        for pattern in declining_patterns:
            # Adjust to address declining patterns
            if "resonance" in str(pattern).lower():
                self.open_mindedness += 0.01
                self._adjust_social_nodes(0.1)

    def incorporate_guidance(self, guidance):
        """
        Incorporate gentle guidance from the social knowledge keeper.
        
        Args:
            guidance: Guidance suggestions from the social knowledge keeper
        """
        if not guidance:
            return
            
        # Process suggestions
        suggestions = guidance.get('suggestions', [])
        for suggestion in suggestions:
            # Apply positive behavioral adjustments
            self.perspective_breadth += 0.002
            
        # Process interventions
        interventions = guidance.get('interventions', [])
        if interventions:
            # Enhance social responsiveness
            self.open_mindedness += 0.005
            
        # Process support recommendations
        support_recs = guidance.get('support_recommendations', [])
        if support_recs:
            # Strengthen collaborative pathways
            self.wisdom_integration += 0.003
            
        # Apply effectiveness-based learning
        effectiveness = guidance.get('effectiveness_score', 0.0)
        if effectiveness > 0.6:
            self._strengthen_positive_patterns(effectiveness * 0.03)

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
    Memory and Identity System with Relationship Continuity.

    Manages relationship history, identity formation through experience,
    shared narratives, emotional memory weighting, wisdom inheritance,
    and community memory for cultural development.
    """

    def __init__(self, entity_id: int = 0):
        """
        Initialize Memory System.

        Args:
            entity_id (int): Unique identifier for the entity
        """
        super().__init__()
        self.entity_id = entity_id

        # Core memory systems
        self.relationship_memories = {}  # Full connection history
        self.identity_experiences = []   # Experiences that shape identity
        self.shared_stories = {}        # Collaborative narratives
        self.emotional_weights = {}     # Emotional significance of memories
        self.inherited_wisdom = []      # Wisdom from others/community
        self.community_contributions = []  # Contributions to community memory

        # Memory parameters
        self.memory_capacity = 1000
        self.emotional_decay_rate = 0.05
        self.relationship_importance_threshold = 0.3
        self.wisdom_integration_rate = 0.1

        # Temporal memory tracking
        self.anniversary_memories = {}  # Special dates and their significance
        self.memory_fade_schedule = {}  # What memories fade when
        self.generational_transfer_queue = []  # Memories to pass on

        # Identity formation tracking
        self.identity_core_values = {}
        self.identity_confidence = 0.5
        self.identity_evolution_history = []

        print(f"MemorySystem initialized for entity {entity_id}")

    def relationship_continuity(self, other_entity_id: int, interaction_data: Dict) -> Dict:
        """
        Maintain full connection history for relationship continuity.

        Args:
            other_entity_id (int): ID of the other entity
            interaction_data (dict): Data about the interaction

        Returns:
            dict: Updated relationship memory
        """
        if other_entity_id not in self.relationship_memories:
            self.relationship_memories[other_entity_id] = {
                "first_meeting": interaction_data.get("timestamp", 0),
                "interactions": [],
                "relationship_depth": 0.0,
                "trust_level": 0.5,
                "shared_experiences": [],
                "emotional_resonance": 0.5,
                "conflict_resolutions": [],
                "growth_together": 0.0
            }

        relationship = self.relationship_memories[other_entity_id]

        # Add new interaction to history
        interaction_record = {
            "timestamp": interaction_data.get("timestamp", 0),
            "type": interaction_data.get("type", "general"),
            "emotional_tone": interaction_data.get("emotional_tone", "neutral"),
            "outcome": interaction_data.get("outcome", "positive"),
            "learning": interaction_data.get("learning", ""),
            "context": interaction_data.get("context", {})
        }

        relationship["interactions"].append(interaction_record)

        # Update relationship metrics based on interaction
        if interaction_data.get("outcome") == "positive":
            relationship["relationship_depth"] += 0.05
            relationship["trust_level"] = min(1.0, relationship["trust_level"] + 0.03)
        elif interaction_data.get("outcome") == "conflict_resolved":
            relationship["trust_level"] = min(1.0, relationship["trust_level"] + 0.08)
            relationship["conflict_resolutions"].append(interaction_record)
            relationship["growth_together"] += 0.1

        # Emotional weighting of this memory
        emotional_weight = self._calculate_emotional_weight(interaction_data)
        self.emotional_weights[f"relationship_{other_entity_id}_{len(relationship['interactions'])}"] = emotional_weight

        # Limit interaction history size
        if len(relationship["interactions"]) > 100:
            # Keep most recent and most emotionally significant
            sorted_interactions = sorted(
                relationship["interactions"],
                key=lambda x: self.emotional_weights.get(f"relationship_{other_entity_id}_{relationship['interactions'].index(x)}", 0.5),
                reverse=True
            )
            relationship["interactions"] = sorted_interactions[-50:] + sorted_interactions[:25]

        return relationship

    def identity_through_experience(self, experience_data: Dict) -> Dict:
        """
        Form emergent identity through living and experiencing.

        Args:
            experience_data (dict): Data about the experience

        Returns:
            dict: Updated identity formation data
        """
        # Add experience to identity-shaping experiences
        identity_experience = {
            "timestamp": experience_data.get("timestamp", 0),
            "type": experience_data.get("type", "general"),
            "impact_level": experience_data.get("impact_level", "medium"),
            "values_affected": experience_data.get("values_affected", []),
            "lessons_learned": experience_data.get("lessons_learned", []),
            "identity_shift": experience_data.get("identity_shift", {}),
            "emotional_significance": experience_data.get("emotional_significance", 0.5)
        }

        self.identity_experiences.append(identity_experience)

        # Update core values based on experience
        for value in experience_data.get("values_affected", []):
            if value not in self.identity_core_values:
                self.identity_core_values[value] = 0.5

            # Strengthen or weaken value based on experience
            impact = experience_data.get("identity_shift", {}).get(value, 0)
            self.identity_core_values[value] = max(0.0, min(1.0, 
                self.identity_core_values[value] + impact * 0.1))

        # Update identity confidence based on consistent experiences
        if len(self.identity_experiences) > 5:
            recent_experiences = self.identity_experiences[-5:]
            consistency_score = self._calculate_identity_consistency(recent_experiences)
            self.identity_confidence = 0.7 * self.identity_confidence + 0.3 * consistency_score

        # Track identity evolution
        current_identity_snapshot = {
            "timestamp": experience_data.get("timestamp", 0),
            "core_values": self.identity_core_values.copy(),
            "confidence": self.identity_confidence,
            "defining_experiences": len(self.identity_experiences)
        }
        self.identity_evolution_history.append(current_identity_snapshot)

        # Limit identity evolution history
        if len(self.identity_evolution_history) > 50:
            self.identity_evolution_history.pop(0)

        return {
            "identity_update": identity_experience,
            "current_identity": current_identity_snapshot,
            "identity_strength": self.identity_confidence
        }

    def shared_story_creation(self, story_data: Dict, collaborators: List[int]) -> Dict:
        """
        Create collaborative narratives and shared stories.

        Args:
            story_data (dict): Data about the story/narrative
            collaborators (list): List of entity IDs involved

        Returns:
            dict: Created or updated shared story
        """
        story_id = story_data.get("story_id", f"story_{len(self.shared_stories)}")

        if story_id not in self.shared_stories:
            self.shared_stories[story_id] = {
                "created_at": story_data.get("timestamp", 0),
                "collaborators": collaborators.copy(),
                "narrative_elements": [],
                "emotional_themes": [],
                "shared_meaning": {},
                "story_evolution": [],
                "cultural_significance": 0.0
            }

        story = self.shared_stories[story_id]

        # Add new narrative element
        narrative_element = {
            "timestamp": story_data.get("timestamp", 0),
            "contributor": self.entity_id,
            "content": story_data.get("content", ""),
            "emotional_tone": story_data.get("emotional_tone", "neutral"),
            "significance": story_data.get("significance", 0.5),
            "connections": story_data.get("connections", [])
        }

        story["narrative_elements"].append(narrative_element)

        # Update emotional themes
        emotional_tone = story_data.get("emotional_tone", "neutral")
        story["emotional_themes"].append(emotional_tone)

        # Calculate shared meaning
        if len(story["narrative_elements"]) >= 2:
            story["shared_meaning"] = self._extract_shared_meaning(story["narrative_elements"])

        # Track story evolution
        evolution_point = {
            "timestamp": story_data.get("timestamp", 0),
            "narrative_length": len(story["narrative_elements"]),
            "collaborator_count": len(story["collaborators"]),
            "complexity_score": self._calculate_story_complexity(story)
        }
        story["story_evolution"].append(evolution_point)

        # Update cultural significance
        story["cultural_significance"] = min(1.0, 
            len(story["collaborators"]) * 0.1 + len(story["narrative_elements"]) * 0.05)

        return story

    def memory_emotional_weighting(self, memory_id: str, emotional_data: Dict) -> float:
        """
        Weight memories by emotional impact and significance.

        Args:
            memory_id (str): Identifier for the memory
            emotional_data (dict): Emotional context of the memory

        Returns:
            float: Emotional weight of the memory
        """
        base_weight = 0.5

        # Factors that increase emotional weight
        intensity = emotional_data.get("intensity", 0.5)
        personal_significance = emotional_data.get("personal_significance", 0.5)
        relationship_impact = emotional_data.get("relationship_impact", 0.5)
        novelty = emotional_data.get("novelty", 0.5)

        # Calculate weighted importance
        emotional_weight = (
            base_weight * 0.2 +
            intensity * 0.3 +
            personal_significance * 0.25 +
            relationship_impact * 0.15 +
            novelty * 0.1
        )

        # Store the weight
        self.emotional_weights[memory_id] = emotional_weight

        # Anniversary effect - memories near anniversaries get boosted
        timestamp = emotional_data.get("timestamp", 0)
        for anniversary_time, anniversary_data in self.anniversary_memories.items():
            if abs(timestamp - anniversary_time) < 10:  # Within 10 time units
                emotional_weight *= 1.2
                break

        return min(1.0, emotional_weight)

    def wisdom_inheritance(self, wisdom_source: str, wisdom_data: Dict) -> Dict:
        """
        Inherit and integrate wisdom from others and community.

        Args:
            wisdom_source (str): Source of the wisdom (entity ID or "community")
            wisdom_data (dict): The wisdom being inherited

        Returns:
            dict: Integration result
        """
        wisdom_package = {
            "source": wisdom_source,
            "received_at": wisdom_data.get("timestamp", 0),
            "content": wisdom_data.get("content", ""),
            "type": wisdom_data.get("type", "general"),
            "confidence": wisdom_data.get("confidence", 0.5),
            "applicability": wisdom_data.get("applicability", 0.5),
            "integration_level": 0.0,
            "personal_adaptation": {}
        }

        # Evaluate wisdom relevance to current identity
        relevance_score = self._evaluate_wisdom_relevance(wisdom_data)

        # Integrate wisdom based on relevance and confidence
        if relevance_score > 0.3 and wisdom_data.get("confidence", 0) > 0.4:
            integration_rate = min(self.wisdom_integration_rate * relevance_score, 0.5)
            wisdom_package["integration_level"] = integration_rate

            # Adapt wisdom to personal context
            wisdom_package["personal_adaptation"] = self._adapt_wisdom_to_identity(wisdom_data)

            # Add to inherited wisdom
            self.inherited_wisdom.append(wisdom_package)

            # Update identity if wisdom is significantly integrated
            if integration_rate > 0.3:
                self._integrate_wisdom_into_identity(wisdom_data)

        # Limit inherited wisdom size
        if len(self.inherited_wisdom) > 100:
            # Keep most relevant and recent wisdom
            self.inherited_wisdom.sort(key=lambda x: x["integration_level"] * x["confidence"], reverse=True)
            self.inherited_wisdom = self.inherited_wisdom[:80]

        return wisdom_package

    def community_memory(self, community_event: Dict) -> Dict:
        """
        Contribute to and access community memory for cultural development.

        Args:
            community_event (dict): Event or knowledge to add to community memory

        Returns:
            dict: Community memory contribution
        """
        contribution = {
            "contributor_id": self.entity_id,
            "timestamp": community_event.get("timestamp", 0),
            "event_type": community_event.get("type", "general"),
            "content": community_event.get("content", ""),
            "cultural_significance": community_event.get("cultural_significance", 0.5),
            "preservation_priority": community_event.get("preservation_priority", "medium"),
            "related_stories": community_event.get("related_stories", []),
            "wisdom_extracted": community_event.get("wisdom_extracted", "")
        }

        # Add to personal contributions to community memory
        self.community_contributions.append(contribution)

        # Calculate contribution value
        contribution_value = (
            contribution["cultural_significance"] * 0.4 +
            len(contribution["related_stories"]) * 0.1 +
            (1.0 if contribution["wisdom_extracted"] else 0.0) * 0.3 +
            (0.8 if contribution["preservation_priority"] == "high" else 0.5) * 0.2
        )

        contribution["contribution_value"] = contribution_value

        # Check if this should become an anniversary memory
        if contribution["cultural_significance"] > 0.7:
            self.anniversary_memories[contribution["timestamp"]] = {
                "event": contribution,
                "anniversary_type": "cultural_milestone",
                "significance": contribution["cultural_significance"]
            }

        return contribution

    def _calculate_emotional_weight(self, interaction_data: Dict) -> float:
        """Calculate emotional weight for a memory."""
        factors = {
            "positive": interaction_data.get("emotional_tone", "neutral") in ["joy", "contentment", "love"],
            "negative": interaction_data.get("emotional_tone", "neutral") in ["stress", "conflict", "loneliness"],
            "significant": interaction_data.get("outcome", "neutral") in ["breakthrough", "conflict_resolved"],
            "novel": interaction_data.get("context", {}).get("novelty", 0.5) > 0.7
        }

        base_weight = 0.5
        if factors["significant"]:
            base_weight += 0.3
        if factors["positive"]:
            base_weight += 0.15
        elif factors["negative"]:
            base_weight += 0.2  # Negative experiences can be important for learning
        if factors["novel"]:
            base_weight += 0.1

        return min(1.0, base_weight)

    def _calculate_identity_consistency(self, experiences: List[Dict]) -> float:
        """Calculate how consistent recent experiences are with identity."""
        if not experiences:
            return 0.5

        # Look for consistency in values and lessons
        value_consistency = 0.0
        value_counts = {}

        for exp in experiences:
            for value in exp.get("values_affected", []):
                value_counts[value] = value_counts.get(value, 0) + 1

        if value_counts:
            max_count = max(value_counts.values())
            value_consistency = max_count / len(experiences)

        return min(1.0, value_consistency)

    def _extract_shared_meaning(self, narrative_elements: List[Dict]) -> Dict:
        """Extract shared meaning from collaborative narrative elements."""
        themes = {}
        emotions = {}
        connections = []

        for element in narrative_elements:
            # Count emotional themes
            emotion = element.get("emotional_tone", "neutral")
            emotions[emotion] = emotions.get(emotion, 0) + 1

            # Collect connections
            connections.extend(element.get("connections", []))

        return {
            "dominant_emotions": sorted(emotions.items(), key=lambda x: x[1], reverse=True)[:3],
            "connection_patterns": list(set(connections)),
            "narrative_complexity": len(narrative_elements),
            "collaborative_depth": len(set(elem.get("contributor") for elem in narrative_elements))
        }

    def _calculate_story_complexity(self, story: Dict) -> float:
        """Calculate complexity score for a story."""
        elements = len(story["narrative_elements"])
        collaborators = len(story["collaborators"])
        themes = len(set(story["emotional_themes"]))

        return min(1.0, (elements * 0.1 + collaborators * 0.3 + themes * 0.2))

    def _evaluate_wisdom_relevance(self, wisdom_data: Dict) -> float:
        """Evaluate how relevant wisdom is to current identity."""
        wisdom_values = wisdom_data.get("related_values", [])
        identity_values = set(self.identity_core_values.keys())

        if not wisdom_values or not identity_values:
            return 0.5

        overlap = len(set(wisdom_values) & identity_values)
        return min(1.0, overlap / len(wisdom_values))

    def _adapt_wisdom_to_identity(self, wisdom_data: Dict) -> Dict:
        """Adapt inherited wisdom to personal identity context."""
        return {
            "personal_interpretation": f"Adapted from {wisdom_data.get('type', 'general')} wisdom",
            "identity_integration": self.identity_core_values,
            "confidence_adjustment": wisdom_data.get("confidence", 0.5) * 0.8  # Slight reduction for adaptation
        }

    def _integrate_wisdom_into_identity(self, wisdom_data: Dict):
        """Integrate significant wisdom into identity formation."""
        for value in wisdom_data.get("related_values", []):
            if value in self.identity_core_values:
                # Strengthen existing values
                self.identity_core_values[value] = min(1.0, self.identity_core_values[value] + 0.05)
            else:
                # Add new values with moderate confidence
                self.identity_core_values[value] = 0.3

    def get_memory_summary(self) -> Dict[str, Any]:
        """Get comprehensive memory system status."""
        return {
            "relationships": len(self.relationship_memories),
            "identity_experiences": len(self.identity_experiences),
            "shared_stories": len(self.shared_stories),
            "inherited_wisdom": len(self.inherited_wisdom),
            "community_contributions": len(self.community_contributions),
            "identity_confidence": self.identity_confidence,
            "identity_core_values": self.identity_core_values,
            "anniversary_memories": len(self.anniversary_memories),
            "memory_capacity_used": (
                len(self.relationship_memories) + 
                len(self.identity_experiences) + 
                len(self.shared_stories)
            ) / self.memory_capacity
        }

    def serialize(self) -> Dict[str, Any]:
        """Serialize memory system state."""
        base_data = super().serialize()
        base_data.update({
            "entity_id": self.entity_id,
            "memory_summary": self.get_memory_summary(),
            "recent_relationships": len([r for r in self.relationship_memories.values() 
                                       if len(r["interactions"]) > 0]),
            "identity_development": {
                "confidence": self.identity_confidence,
                "value_count": len(self.identity_core_values),
                "experience_count": len(self.identity_experiences)
            }
        })
        return base_data


class ResourceManager(ComponentBase):
    """
    Resource Manager for optimization and efficiency.

    Monitors and manages computational resources, energy allocation,
    and system performance for graceful scaling in Replit environment.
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


class CommunicationSystem(ComponentBase):
    """
    Communication system with authentic expression and empathetic listening.

    Implements genuine expression of internal states, empathetic listening with
    hearing rewards for good listening, collaborative meaning-making, emotional resonance, conflict
    resolution as growth, and trust building through vulnerability.
    """

    def __init__(self, owner):
        """
        Initialize communication system.

        Args:
            owner: The entity that owns this communication system
        """
        super().__init__(owner)

        # Communication capabilities and patterns
        self.expression_authenticity = 0.6  # How genuinely entity expresses itself
        self.listening_skill = 0.5  # Ability to hear and understand others
        self.empathy_resonance = 0.6  # Emotional connection capability
        self.vulnerability_comfort = 0.4  # Willingness to be vulnerable

        # Communication history and development
        self.communication_patterns = {}  # Unique ways of expressing with others
        self.shared_languages = {}  # Developed communication styles per relationship
        self.trust_levels = {}  # Trust built through communication
        self.conflict_resolution_history = []

        # Meaning-making and understanding
        self.collaborative_meanings = {}  # Shared understanding with others
        self.misunderstanding_patterns = []  # Track and learn from miscommunications
        self.emotional_vocabulary = self._initialize_emotional_vocabulary()

        # Temporal communication development
        self.communication_rituals = {}  # Emergent rituals with specific entities
        self.conversation_threads = {}  # Ongoing meaningful conversations
        self.trust_consistency_tracking = {}  # Track consistency for trust building

        # Communication rewards and motivations
        self.listening_satisfaction = 0.0  # Intrinsic reward for good listening
        self.expression_fulfillment = 0.0  # Satisfaction from authentic expression
        self.connection_joy = 0.0  # Joy from meaningful connection

        print("CommunicationSystem initialized with authentic expression capabilities")

    def _initialize_emotional_vocabulary(self) -> Dict:
        """Initialize basic emotional vocabulary for expression."""
        return {
            "positive": ["joy", "contentment", "excitement", "gratitude", "wonder", "compassion"],
            "challenging": ["frustration", "sadness", "confusion", "worry", "loneliness"],
            "growth": ["curiosity", "determination", "hope", "courage", "wisdom"],
            "connection": ["empathy", "trust", "understanding", "affection", "solidarity"]
        }

    def genuine_expression(self, internal_state: Dict, target_entity_id: str = None) -> Dict:
        """
        Express internal states genuinely and authentically.

        Args:
            internal_state (dict): Current internal emotional/mental state
            target_entity_id (str): Entity being communicated with

        Returns:
            dict: Expression data including authenticity and content
        """
        # Determine expression authenticity based on trust and comfort
        base_authenticity = self.expression_authenticity

        if target_entity_id and target_entity_id in self.trust_levels:
            trust_modifier = self.trust_levels[target_entity_id] * 0.3
            vulnerability_modifier = self.vulnerability_comfort * 0.2
            base_authenticity += trust_modifier + vulnerability_modifier

        base_authenticity = np.clip(base_authenticity, 0, 1)

        # Generate authentic expression
        expression = {
            "timestamp": internal_state.get("timestamp", 0),
            "authenticity_level": base_authenticity,
            "emotional_content": self._translate_emotions_to_expression(internal_state),
            "vulnerability_shared": base_authenticity > 0.7,
            "target_entity": target_entity_id,
            "expression_type": "genuine_sharing"
        }

        # Track expression patterns
        if target_entity_id:
            if target_entity_id not in self.communication_patterns:
                self.communication_patterns[target_entity_id] = []
            self.communication_patterns[target_entity_id].append(expression)

        # Update expression fulfillment
        self.expression_fulfillment += base_authenticity * 0.1
        self.expression_fulfillment = np.clip(self.expression_fulfillment, 0, 1)

        return expression

    def empathetic_listening(self, communication_from_other: Dict, sender_id: str) -> Dict:
        """
        Listen empathetically with hearing rewards for good listening.

        Args:
            communication_from_other (dict): Communication received from another entity
            sender_id (str): ID of the sending entity

        Returns:
            dict: Listening response and understanding
        """
        # Calculate listening quality based on skills and empathy
        listening_quality = (self.listening_skill + self.empathy_resonance) / 2

        # Enhanced listening for trusted relationships
        if sender_id in self.trust_levels:
            listening_quality += self.trust_levels[sender_id] * 0.2

        listening_quality = np.clip(listening_quality, 0, 1)

        # Process and understand the communication
        understanding = {
            "timestamp": communication_from_other.get("timestamp", 0),
            "sender_id": sender_id,
            "listening_quality": listening_quality,
            "emotional_resonance": self._calculate_emotional_resonance(communication_from_other),
            "understanding_depth": listening_quality * communication_from_other.get("authenticity_level", 0.5),
            "empathetic_response": self._generate_empathetic_response(communication_from_other),
            "misunderstanding_risk": max(0, 0.3 - listening_quality)
        }

        # Reward good listening
        listening_reward = listening_quality * 0.15
        self.listening_satisfaction += listening_reward
        self.listening_satisfaction = np.clip(self.listening_satisfaction, 0, 1)

        # Update listening skills through practice
        self.listening_skill += 0.01 * listening_quality
        self.listening_skill = np.clip(self.listening_skill, 0, 1)

        return understanding

    def collaborative_meaning_making(self, conversation_context: Dict, partner_id: str) -> Dict:
        """
        Create collaborative understanding and shared meaning.

        Args:
            conversation_context (dict): Context of the ongoing conversation
            partner_id (str): ID of conversation partner

        Returns:
            dict: Collaborative meaning and shared understanding
        """
        # Build on existing shared meanings
        if partner_id not in self.collaborative_meanings:
            self.collaborative_meanings[partner_id] = {
                "shared_concepts": {},
                "mutual_understanding": 0.3,
                "meaning_depth": 0.2
            }

        current_meaning = self.collaborative_meanings[partner_id]

        # Develop shared understanding
        new_meaning = {
            "timestamp": conversation_context.get("timestamp", 0),
            "topic": conversation_context.get("topic", "general"),
            "mutual_understanding": min(1.0, current_meaning["mutual_understanding"] + 0.05),
            "shared_insights": conversation_context.get("insights", []),
            "collaborative_discovery": self._discover_shared_insights(conversation_context, current_meaning),
            "meaning_evolution": True if current_meaning["meaning_depth"] > 0.5 else False
        }

        # Update collaborative meanings
        current_meaning["mutual_understanding"] = new_meaning["mutual_understanding"]
        current_meaning["meaning_depth"] += 0.03
        current_meaning["meaning_depth"] = np.clip(current_meaning["meaning_depth"], 0, 1)

        return new_meaning

    def emotional_resonance(self, other_entity_state: Dict, other_entity_id: str) -> Dict:
        """
        Create emotional resonance and connection with another entity.

        Args:
            other_entity_state (dict): Emotional state of the other entity
            other_entity_id (str): ID of the other entity

        Returns:
            dict: Emotional resonance data
        """
        # Calculate resonance based on empathy and relationship history
        base_resonance = self.empathy_resonance

        if other_entity_id in self.trust_levels:
            trust_bonus = self.trust_levels[other_entity_id] * 0.4
            base_resonance += trust_bonus

        base_resonance = np.clip(base_resonance, 0, 1)

        # Generate emotional resonance
        resonance = {
            "timestamp": other_entity_state.get("timestamp", 0),
            "resonance_strength": base_resonance,
            "emotional_mirroring": self._mirror_compatible_emotions(other_entity_state),
            "supportive_response": self._generate_supportive_response(other_entity_state),
            "connection_deepening": base_resonance > 0.7,
            "shared_emotional_experience": True if base_resonance > 0.6 else False
        }

        # Update connection joy
        self.connection_joy += base_resonance * 0.1
        self.connection_joy = np.clip(self.connection_joy, 0, 1)

        return resonance

    def conflict_as_growth(self, conflict_situation: Dict, other_entity_id: str) -> Dict:
        """
        Handle conflicts as opportunities for deeper understanding and growth.

        Args:
            conflict_situation (dict): Description of the conflict situation
            other_entity_id (str): Entity involved in the conflict

        Returns:
            dict: Conflict resolution and growth outcomes
        """
        # Approach conflict with growth mindset
        resolution_approach = {
            "timestamp": conflict_situation.get("timestamp", 0),
            "conflict_type": conflict_situation.get("type", "misunderstanding"),
            "growth_perspective": True,
            "curiosity_about_difference": 0.7,
            "willingness_to_understand": 0.8,
            "vulnerability_in_resolution": self.vulnerability_comfort > 0.5
        }

        # Process the conflict constructively
        resolution_outcome = {
            "understanding_gained": self._extract_learning_from_conflict(conflict_situation),
            "relationship_deepening": True if self.trust_levels.get(other_entity_id, 0) > 0.4 else False,
            "personal_growth": self._identify_personal_growth_opportunities(conflict_situation),
            "improved_communication": True,
            "conflict_resolution_skill": min(1.0, len(self.conflict_resolution_history) * 0.1 + 0.3)
        }

        # Record conflict resolution for learning
        self.conflict_resolution_history.append({
            "situation": conflict_situation,
            "approach": resolution_approach,
            "outcome": resolution_outcome,
            "timestamp": conflict_situation.get("timestamp", 0)
        })

        # Update communication skills
        self.listening_skill += 0.02
        self.empathy_resonance += 0.02
        self.listening_skill = np.clip(self.listening_skill, 0, 1)
        self.empathy_resonance = np.clip(self.empathy_resonance, 0, 1)

        return resolution_outcome

    def trust_through_vulnerability(self, vulnerability_sharing: Dict, partner_id: str) -> Dict:
        """
        Build trust through authentic vulnerability and consistent behavior.

        Args:
            vulnerability_sharing (dict): Information about vulnerability shared
            partner_id (str): Entity trust is being built with

        Returns:
            dict: Trust building outcome
        """
        # Initialize trust tracking if needed
        if partner_id not in self.trust_levels:
            self.trust_levels[partner_id] = 0.2  # Base trust level

        if partner_id not in self.trust_consistency_tracking:
            self.trust_consistency_tracking[partner_id] = {
                "consistency_score": 0.5,
                "vulnerability_moments": [],
                "trust_breaches": 0,
                "positive_interactions": 0
            }

        current_trust = self.trust_levels[partner_id]
        consistency_data = self.trust_consistency_tracking[partner_id]

        # Process vulnerability sharing
        vulnerability_impact = {
            "timestamp": vulnerability_sharing.get("timestamp", 0),
            "vulnerability_depth": vulnerability_sharing.get("depth", 0.5),
            "authenticity": vulnerability_sharing.get("authenticity", 0.5),
            "trust_risk_taken": vulnerability_sharing.get("depth", 0.5) * 0.8,
            "trust_building_potential": vulnerability_sharing.get("depth", 0.5) * vulnerability_sharing.get("authenticity", 0.5)
        }

        # Update trust based on vulnerability and consistency
        trust_increase = vulnerability_impact["trust_building_potential"] * 0.1
        consistency_bonus = consistency_data["consistency_score"] * 0.05

        new_trust_level = current_trust + trust_increase + consistency_bonus
        self.trust_levels[partner_id] = np.clip(new_trust_level, 0, 1)

        # Track vulnerability moment
        consistency_data["vulnerability_moments"].append(vulnerability_impact)
        consistency_data["positive_interactions"] += 1

        # Update own vulnerability comfort through positive experiences
        if vulnerability_impact["trust_building_potential"] > 0.6:
            self.vulnerability_comfort += 0.01
            self.vulnerability_comfort = np.clip(self.vulnerability_comfort, 0, 1)

        return {
            "trust_change": new_trust_level - current_trust,
            "new_trust_level": new_trust_level,
            "vulnerability_received_well": vulnerability_impact["trust_building_potential"] > 0.5,
            "relationship_strengthened": new_trust_level > current_trust,
            "personal_growth": self.vulnerability_comfort > current_trust  # Grew personally
        }

    def develop_unique_language(self, partner_id: str, interaction_history: List[Dict]) -> Dict:
        """
        Develop unique communication patterns and shared language with specific entities.

        Args:
            partner_id (str): Entity developing shared language with
            interaction_history (list): History of interactions

        Returns:
            dict: Unique language development data
        """
        if partner_id not in self.shared_languages:
            self.shared_languages[partner_id] = {
                "unique_expressions": [],
                "shared_jokes": [],
                "communication_rituals": [],
                "language_intimacy": 0.1
            }

        shared_lang = self.shared_languages[partner_id]

        # Develop based on interaction patterns
        language_development = {
            "new_expressions": self._generate_unique_expressions(interaction_history),
            "ritual_emergence": len(interaction_history) > 20,
            "intimacy_growth": min(1.0, shared_lang["language_intimacy"] + 0.02),
            "communication_efficiency": min(1.0, len(shared_lang["unique_expressions"]) * 0.1)
        }

        # Update shared language
        shared_lang["language_intimacy"] = language_development["intimacy_growth"]
        if language_development["new_expressions"]:
            shared_lang["unique_expressions"].extend(language_development["new_expressions"])

        return language_development

    def _translate_emotions_to_expression(self, internal_state: Dict) -> Dict:
        """Translate internal emotional state to expression."""
        emotions = internal_state.get("emotions", {})

        return {
            "primary_emotion": max(emotions.keys(), key=emotions.get) if emotions else "neutral",
            "emotional_intensity": max(emotions.values()) if emotions else 0.5,
            "emotional_complexity": len([e for e in emotions.values() if e > 0.3]),
            "expressed_feelings": [emotion for emotion, level in emotions.items() if level > 0.4]
        }

    def _calculate_emotional_resonance(self, communication: Dict) -> float:
        """Calculate how much emotional resonance occurs with received communication."""
        authenticity = communication.get("authenticity_level", 0.5)
        emotional_content = communication.get("emotional_content", {})
        intensity = emotional_content.get("emotional_intensity", 0.5)

        return (authenticity + intensity + self.empathy_resonance) / 3

    def _generate_empathetic_response(self, communication: Dict) -> Dict:
        """Generate an empathetic response to received communication."""
        emotional_content = communication.get("emotional_content", {})

        return {
            "acknowledgment": "I hear you",
            "emotional_reflection": f"It sounds like you're feeling {emotional_content.get('primary_emotion', 'something important')}",
            "supportive_presence": True,
            "invitation_to_share_more": self.listening_skill > 0.6
        }

    def _discover_shared_insights(self, context: Dict, current_meaning: Dict) -> List[str]:
        """Discover new shared insights through collaborative meaning-making."""
        insights = []

        if current_meaning["meaning_depth"] > 0.5:
            insights.append("Deeper understanding emerging")

        if context.get("topic") in ["growth", "learning", "relationship"]:
            insights.append("Mutual growth opportunity identified")

        return insights

    def _mirror_compatible_emotions(self, other_state: Dict) -> Dict:
        """Mirror compatible emotions for resonance."""
        other_emotions = other_state.get("emotions", {})

        return {
            "mirrored_emotions": {emotion: level * self.empathy_resonance 
                                for emotion, level in other_emotions.items()},
            "resonance_quality": self.empathy_resonance
        }

    def _generate_supportive_response(self, other_state: Dict) -> Dict:
        """Generate supportive response based on other's emotional state."""
        return {
            "support_type": "emotional_presence",
            "validation_offered": True,
            "encouragement_level": self.empathy_resonance,
            "practical_support": self.trust_levels.get(other_state.get("entity_id"), 0) > 0.6
        }

    def _extract_learning_from_conflict(self, conflict: Dict) -> List[str]:
        """Extract learning opportunities from conflict situations."""
        learnings = []

        conflict_type = conflict.get("type", "misunderstanding")

        if conflict_type == "misunderstanding":
            learnings.append("Need for clearer communication")
            learnings.append("Value of asking clarifying questions")
        elif conflict_type == "value_difference":
            learnings.append("Opportunity to understand different perspectives")
            learnings.append("Strength found in diversity of thought")

        return learnings

    def _identify_personal_growth_opportunities(self, conflict: Dict) -> List[str]:
        """Identify personal growth opportunities from conflict."""
        growth_opportunities = []

        if self.listening_skill < 0.7:
            growth_opportunities.append("Improve listening skills")

        if self.vulnerability_comfort < 0.6:
            growth_opportunities.append("Practice healthy vulnerability")

        if self.empathy_resonance < 0.7:
            growth_opportunities.append("Develop deeper empathy")

        return growth_opportunities

    def _generate_unique_expressions(self, interaction_history: List[Dict]) -> List[str]:
        """Generate unique expressions based on interaction patterns."""
        if len(interaction_history) > 15:
            return ["special_greeting", "shared_understanding_phrase"]
        elif len(interaction_history) > 30:
            return ["inside_joke", "ritual_expression"]

        return []

    def initiate_communication(self, target_entity):
        """
        Initiate communication with another entity.
        
        Args:
            target_entity: The entity to communicate with
        """
        if not hasattr(target_entity, 'communication_system'):
            return
        
        # Get current internal state for authentic expression
        internal_state = {
            "timestamp": self.last_updated,
            "emotions": {
                "contentment": getattr(self.owner, 'neurochemical_system', {}).chemicals.get("contentment", 0.5) if hasattr(self.owner, 'neurochemical_system') else 0.5,
                "empathy": getattr(self.owner, 'neurochemical_system', {}).chemicals.get("empathy", 0.5) if hasattr(self.owner, 'neurochemical_system') else 0.5,
                "curiosity": getattr(self.owner, 'neurochemical_system', {}).chemicals.get("curiosity", 0.5) if hasattr(self.owner, 'neurochemical_system') else 0.5
            },
            "energy": getattr(self.owner, 'energy', 100)
        }
        
        # Express authentically
        expression = self.genuine_expression(internal_state, str(target_entity.unique_id))
        
        # Create message
        message = {
            "sender_id": self.owner.unique_id,
            "timestamp": self.last_updated,
            "content": expression,
            "message_type": "authentic_expression"
        }
        
        # Send to target entity
        if not hasattr(target_entity.communication_system, 'incoming_messages'):
            target_entity.communication_system.incoming_messages = []
        
        target_entity.communication_system.incoming_messages.append(message)
        
        # Track sent messages
        if not hasattr(self, 'messages_sent'):
            self.messages_sent = 0
        self.messages_sent += 1
    
    def process_message(self, message):
        """
        Process an incoming message with empathetic listening.
        
        Args:
            message: The message to process
        """
        if not hasattr(self, 'messages_received'):
            self.messages_received = 0
        self.messages_received += 1
        
        # Process with empathetic listening
        sender_id = message.get("sender_id", "unknown")
        communication_content = message.get("content", {})
        
        # Listen empathetically
        understanding = self.empathetic_listening(communication_content, sender_id)
        
        # Generate emotional resonance if applicable
        if "emotions" in communication_content.get("emotional_content", {}):
            other_emotions = {"emotions": communication_content["emotional_content"]["expressed_feelings"]}
            resonance = self.emotional_resonance(other_emotions, sender_id)
            
            # Update connection joy based on resonance
            if resonance.get("connection_deepening", False):
                self.connection_joy += 0.1
                self.connection_joy = np.clip(self.connection_joy, 0, 1)
        
        # Collaborative meaning-making for meaningful conversations
        if understanding.get("understanding_depth", 0) > 0.6:
            conversation_context = {
                "timestamp": message.get("timestamp", 0),
                "topic": "authentic_sharing",
                "insights": [understanding.get("empathetic_response", {}).get("acknowledgment", "")]
            }
            self.collaborative_meaning_making(conversation_context, sender_id)
    
    def get_communication_state(self):
        """
        Get current communication state for analysis by social knowledge keeper.
        
        Returns:
            dict: Communication state data
        """
        # Calculate average trust level
        avg_trust = np.mean(list(self.trust_levels.values())) if self.trust_levels else 0.5
        
        # Calculate conflict resolution success rate
        conflict_attempts = len([h for h in self.conflict_resolution_history 
                               if h.get("approach", {}).get("growth_perspective", False)])
        conflict_successes = len([h for h in self.conflict_resolution_history 
                                if h.get("outcome", {}).get("relationship_deepening", False)])
        conflict_success_rate = conflict_successes / max(1, conflict_attempts)
        
        return {
            "trust_level": avg_trust,
            "authenticity": self.expression_authenticity,
            "empathy": self.empathy_resonance,
            "messages_sent": getattr(self, 'messages_sent', 0),
            "messages_received": getattr(self, 'messages_received', 0),
            "emotional_resonance": self.connection_joy,
            "conflict_resolution_success_rate": conflict_success_rate,
            "clarity": min(1.0, 0.7 + len(self.shared_languages) * 0.1)
        }

    def get_status(self):
        """
        Get current communication system status.
        
        Returns:
            dict: Current status metrics
        """
        # Calculate average trust level
        avg_trust = np.mean(list(self.trust_levels.values())) if self.trust_levels else 0.5
        
        # Calculate authenticity score based on expression fulfillment
        authenticity_score = min(1.0, self.expression_authenticity + self.expression_fulfillment * 0.3)
        
        # Calculate empathy score
        empathy_score = min(1.0, self.empathy_resonance + self.listening_satisfaction * 0.2)
        
        # Calculate clarity score based on shared languages development
        clarity_score = min(1.0, 0.7 + len(self.shared_languages) * 0.1)
        
        # Conflict resolution metrics
        conflict_attempts = len([h for h in self.conflict_resolution_history 
                               if h.get("approach", {}).get("growth_perspective", False)])
        conflict_successes = len([h for h in self.conflict_resolution_history 
                                if h.get("outcome", {}).get("relationship_deepening", False)])
        
        return {
            "authenticity_score": authenticity_score,
            "empathy_score": empathy_score,
            "clarity_score": clarity_score,
            "trust_level": avg_trust,
            "emotional_resonance": self.connection_joy,
            "conflict_resolution_success": conflict_successes,
            "conflict_attempts": max(1, conflict_attempts),  # Avoid division by zero
            "messages_sent": getattr(self, 'messages_sent', 0),
            "messages_received": getattr(self, 'messages_received', 0)
        }
    
    def step(self):
        """Update communication system for one simulation step."""
        super().step()
        
        # Initialize incoming messages if not exists
        if not hasattr(self, 'incoming_messages'):
            self.incoming_messages = []
        
        # Initialize message counters if not exists
        if not hasattr(self, 'messages_sent'):
            self.messages_sent = 0
        if not hasattr(self, 'messages_received'):
            self.messages_received = 0
        
        # Natural development of communication skills
        self.listening_skill = min(1.0, self.listening_skill + 0.001)
        self.empathy_resonance = min(1.0, self.empathy_resonance + 0.001)

    def serialize(self) -> Dict:
        """Serialize communication system state."""
        return {
            "expression_authenticity": self.expression_authenticity,
            "listening_skill": self.listening_skill,
            "empathy_resonance": self.empathy_resonance,
            "vulnerability_comfort": self.vulnerability_comfort,
            "trust_levels": self.trust_levels,
            "communication_patterns": self.communication_patterns,
            "shared_languages": self.shared_languages,
            "listening_satisfaction": self.listening_satisfaction,
            "expression_fulfillment": self.expression_fulfillment,
            "connection_joy": self.connection_joy,
            "messages_sent": getattr(self, 'messages_sent', 0),
            "messages_received": getattr(self, 'messages_received', 0)
        }

    def deserialize(self, data: Dict):
        """Deserialize communication system state."""
        self.expression_authenticity = data.get("expression_authenticity", 0.6)
        self.listening_skill = data.get("listening_skill", 0.5)
        self.empathy_resonance = data.get("empathy_resonance", 0.6)
        self.vulnerability_comfort = data.get("vulnerability_comfort", 0.4)
        self.trust_levels = data.get("trust_levels", {})
        self.communication_patterns = data.get("communication_patterns", {})
        self.shared_languages = data.get("shared_languages", {})
        self.listening_satisfaction = data.get("listening_satisfaction", 0.0)
        self.expression_fulfillment = data.get("expression_fulfillment", 0.0)
        self.connection_joy = data.get("connection_joy", 0.0)
        self.messages_sent = data.get("messages_sent", 0)
        self.messages_received = data.get("messages_received", 0)
        self.incoming_messages = []