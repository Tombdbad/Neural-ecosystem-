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
    Neurochemical system with intrinsic reward mechanisms.
    
    Manages the chemical substrate that drives motivation, emotion,
    and natural balance-seeking behavior.
    """
    
    def __init__(self, owner=None):
        """
        Initialize neurochemical system.
        
        Args:
            owner: The entity that owns this component
        """
        super().__init__(owner)
        
        # Base neurochemicals (placeholder for future implementation)
        self.chemicals = {
            "contentment": 0.5,
            "curiosity": 0.7,
            "empathy": 0.6,
            "courage": 0.5,
            "stress": 0.2,
            "loneliness": 0.3,
            "confusion": 0.1
        }
        
        # Special amplifiers (to be implemented in future prompts)
        self.compassion_amplifier = 0.5
        self.wisdom_integrator = 0.3
        
        print("NeurochemicalSystem initialized with base chemicals")
    
    def intrinsic_reward_amplification(self, action_type: str, outcome: Dict):
        """
        Amplify intrinsic rewards for cooperative and growth-oriented actions.
        
        Args:
            action_type (str): Type of action taken
            outcome (dict): Results of the action
        """
        # Placeholder for cooperation reward system
        if action_type == "cooperation":
            self.chemicals["contentment"] += 0.1
            self.chemicals["empathy"] += 0.05
        elif action_type == "learning":
            self.chemicals["curiosity"] += 0.1
            self.chemicals["contentment"] += 0.05
        
        # Clip values to valid range
        for chemical in self.chemicals:
            self.chemicals[chemical] = np.clip(self.chemicals[chemical], 0, 1)
    
    def step(self):
        """Update neurochemical system for one simulation step."""
        super().step()
        
        # Basic chemical regulation (homeostasis)
        for chemical in self.chemicals:
            # Gradual return to baseline
            if chemical in ["contentment", "curiosity", "empathy", "courage"]:
                baseline = 0.5
            else:  # stress, loneliness, confusion
                baseline = 0.2
            
            current = self.chemicals[chemical]
            self.chemicals[chemical] += (baseline - current) * 0.01
            self.chemicals[chemical] = np.clip(self.chemicals[chemical], 0, 1)
    
    def serialize(self) -> Dict[str, Any]:
        """Serialize neurochemical system state."""
        base_data = super().serialize()
        base_data.update({
            "chemicals": self.chemicals.copy(),
            "compassion_amplifier": self.compassion_amplifier,
            "wisdom_integrator": self.wisdom_integrator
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
