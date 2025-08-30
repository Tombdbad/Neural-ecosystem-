"""
Knowledge Keeper systems for symbiotic learning and guidance.
Mesa 3.2.0 compatible implementation with foundation for dual LLM architecture.
"""

import json
import numpy as np
from typing import Dict, List, Any, Optional


class KnowledgeKeeper:
    """
    Base Knowledge Keeper system for symbiotic learning.
    
    This provides the foundation for dual LLM architecture that will be
    implemented in future prompts. Currently serves as a data collection
    and pattern recognition system.
    """
    
    def __init__(self, model):
        """
        Initialize Knowledge Keeper system.
        
        Args:
            model: The Mesa model instance
        """
        self.model = model
        self.initialized_at = model.steps if hasattr(model, 'steps') else 0
        
        # Pattern recognition and learning
        self.observed_patterns = []
        self.interaction_history = []
        self.wisdom_accumulation = {}
        
        # Symbiotic learning parameters
        self.learning_rate = 0.1
        self.pattern_threshold = 0.7
        self.max_history_size = 1000
        
        # Foundation for future dual LLM architecture
        self.social_insights = {}  # Will become social_prefrontal_cortex
        self.emotional_insights = {}  # Will become social_limbic_system
        
        print("KnowledgeKeeper initialized - foundation for symbiotic learning")
    
    def observe_entity_behavior(self, entity, behavior_data: Dict):
        """
        Observe and learn from entity behavior patterns.
        
        Args:
            entity: The entity being observed
            behavior_data (dict): Data about the entity's behavior
        """
        observation = {
            "timestamp": self.model.steps,
            "entity_id": entity.unique_id if hasattr(entity, 'unique_id') else "unknown",
            "behavior_type": behavior_data.get("type", "unknown"),
            "context": behavior_data.get("context", {}),
            "outcome": behavior_data.get("outcome", {}),
            "emotional_state": behavior_data.get("emotional_state", {})
        }
        
        self.interaction_history.append(observation)
        
        # Manage history size
        if len(self.interaction_history) > self.max_history_size:
            self.interaction_history.pop(0)
        
        # Basic pattern recognition
        self._analyze_behavior_patterns(observation)
    
    def _analyze_behavior_patterns(self, observation: Dict):
        """
        Analyze behavior patterns for learning opportunities.
        
        Args:
            observation (dict): Behavior observation data
        """
        behavior_type = observation.get("behavior_type", "unknown")
        entity_id = observation.get("entity_id", "unknown")
        
        # Track behavior frequency
        pattern_key = f"{entity_id}_{behavior_type}"
        if pattern_key not in self.wisdom_accumulation:
            self.wisdom_accumulation[pattern_key] = {
                "frequency": 0,
                "success_rate": 0.5,
                "contexts": [],
                "outcomes": []
            }
        
        self.wisdom_accumulation[pattern_key]["frequency"] += 1
        self.wisdom_accumulation[pattern_key]["contexts"].append(
            observation.get("context", {})
        )
        self.wisdom_accumulation[pattern_key]["outcomes"].append(
            observation.get("outcome", {})
        )
        
        # Calculate success rate based on outcomes
        outcomes = self.wisdom_accumulation[pattern_key]["outcomes"]
        if outcomes:
            success_scores = [
                o.get("success", 0.5) for o in outcomes if isinstance(o, dict)
            ]
            if success_scores:
                self.wisdom_accumulation[pattern_key]["success_rate"] = np.mean(success_scores)
    
    def symbiotic_learning(self, entities: List):
        """
        Learn from entity interactions and relationships.
        
        Args:
            entities (list): List of entities to learn from
        """
        if len(entities) < 2:
            return
        
        # Analyze social dynamics
        for i, entity1 in enumerate(entities):
            for j, entity2 in enumerate(entities[i+1:], i+1):
                # Basic social analysis (foundation for future LLM enhancement)
                social_data = self._analyze_social_interaction(entity1, entity2)
                self.social_insights[f"{entity1.unique_id}_{entity2.unique_id}"] = social_data
    
    def _analyze_social_interaction(self, entity1, entity2):
        """
        Analyze social interaction between two entities.
        
        Args:
            entity1: First entity
            entity2: Second entity
        
        Returns:
            dict: Social analysis data
        """
        # Basic proximity and compatibility analysis
        analysis = {
            "timestamp": self.model.steps,
            "compatibility": np.random.random(),  # Placeholder for future analysis
            "interaction_frequency": 0,
            "relationship_quality": 0.5,
            "cooperation_potential": 0.5
        }
        
        # This will be enhanced with LLM analysis in future prompts
        return analysis
    
    def pattern_recognition(self) -> Dict[str, Any]:
        """
        Recognize emerging patterns in the ecosystem.
        
        Returns:
            dict: Recognized patterns and insights
        """
        patterns = {
            "behavioral_patterns": {},
            "social_patterns": {},
            "temporal_patterns": {},
            "emergence_indicators": {}
        }
        
        # Analyze behavioral patterns
        for pattern_key, data in self.wisdom_accumulation.items():
            if data["frequency"] > 5:  # Significant pattern
                patterns["behavioral_patterns"][pattern_key] = {
                    "frequency": data["frequency"],
                    "success_rate": data["success_rate"],
                    "reliability": min(1.0, data["frequency"] / 20.0)
                }
        
        # Analyze social patterns
        if self.social_insights:
            social_pattern_count = len(self.social_insights)
            avg_compatibility = np.mean([
                data.get("compatibility", 0.5) 
                for data in self.social_insights.values()
            ])
            patterns["social_patterns"] = {
                "interaction_count": social_pattern_count,
                "avg_compatibility": avg_compatibility,
                "cooperation_level": avg_compatibility * 0.8  # Simplified calculation
            }
        
        return patterns
    
    def gentle_guidance(self, entity, situation: Dict) -> Dict[str, Any]:
        """
        Provide gentle guidance based on accumulated wisdom.
        
        Args:
            entity: Entity requesting guidance
            situation (dict): Current situation context
        
        Returns:
            dict: Guidance suggestions
        """
        entity_id = entity.unique_id if hasattr(entity, 'unique_id') else "unknown"
        situation_type = situation.get("type", "general")
        
        # Find relevant patterns for this entity and situation
        relevant_patterns = [
            (key, data) for key, data in self.wisdom_accumulation.items()
            if entity_id in key or situation_type in key
        ]
        
        guidance = {
            "confidence": 0.5,
            "suggestions": [],
            "cautions": [],
            "opportunities": []
        }
        
        # Generate guidance based on patterns
        if relevant_patterns:
            # Find most successful patterns
            successful_patterns = [
                (key, data) for key, data in relevant_patterns
                if data["success_rate"] > 0.6
            ]
            
            if successful_patterns:
                guidance["confidence"] = 0.8
                guidance["suggestions"] = [
                    f"Consider approach similar to {key.split('_')[1]}"
                    for key, _ in successful_patterns[:3]
                ]
            
            # Find potential issues
            problematic_patterns = [
                (key, data) for key, data in relevant_patterns
                if data["success_rate"] < 0.4
            ]
            
            if problematic_patterns:
                guidance["cautions"] = [
                    f"Be careful with {key.split('_')[1]} approach"
                    for key, _ in problematic_patterns[:2]
                ]
        
        return guidance
    
    def step(self):
        """Update Knowledge Keeper for one simulation step."""
        # Collect observations from all entities
        if hasattr(self.model, 'agents') and len(self.model.agents) > 0:
            for agent in self.model.agents:
                # Create basic behavior observation
                behavior_data = {
                    "type": "routine_step",
                    "context": {"energy": getattr(agent, 'energy', 100)},
                    "outcome": {"success": 0.7},  # Placeholder
                    "emotional_state": {"contentment": 0.6}  # Placeholder
                }
                self.observe_entity_behavior(agent, behavior_data)
            
            # Perform symbiotic learning
            self.symbiotic_learning(list(self.model.agents))
    
    def receive_generational_wisdom(self, wisdom_package: Dict[str, Any]):
        """
        Receive and integrate wisdom from entities for cross-generational transfer.
        
        Args:
            wisdom_package (dict): Package of wisdom from an entity
        """
        if not hasattr(self, 'generational_wisdom'):
            self.generational_wisdom = []
        
        # Add timestamp for tracking
        wisdom_package['received_at'] = self.model.steps
        
        # Store the wisdom package
        self.generational_wisdom.append(wisdom_package)
        
        # Analyze and integrate patterns from the wisdom
        self._integrate_wisdom_patterns(wisdom_package)
        
        # Limit storage to prevent memory overflow
        if len(self.generational_wisdom) > 100:
            self.generational_wisdom.pop(0)
        
        print(f"Knowledge Keeper received wisdom from Entity {wisdom_package.get('contributor_id', 'unknown')} - " +
              f"Values: {list(wisdom_package.get('core_values', {}).keys())}, " +
              f"Character Level: {wisdom_package.get('character_development_level', 0):.2f}")
    
    def _integrate_wisdom_patterns(self, wisdom_package: Dict[str, Any]):
        """
        Integrate wisdom patterns into the knowledge base.
        
        Args:
            wisdom_package (dict): Wisdom package from entity
        """
        # Extract valuable patterns from successful experiences
        successful_patterns = wisdom_package.get('successful_patterns', [])
        
        for pattern in successful_patterns:
            pattern_key = f"wisdom_pattern_{len(self.wisdom_accumulation)}"
            
            self.wisdom_accumulation[pattern_key] = {
                "pattern_type": "generational_wisdom",
                "success_score": pattern.get('success_score', 0.5),
                "motivation_components": pattern.get('motivation_components', {}),
                "context": pattern.get('context', {}),
                "contributor": wisdom_package.get('contributor_id'),
                "received_at": self.model.steps
            }
        
        # Track value evolution patterns
        core_values = wisdom_package.get('core_values', {})
        if core_values:
            if not hasattr(self, 'value_evolution_tracking'):
                self.value_evolution_tracking = {}
            
            contributor_id = wisdom_package.get('contributor_id', 'unknown')
            if contributor_id not in self.value_evolution_tracking:
                self.value_evolution_tracking[contributor_id] = []
            
            self.value_evolution_tracking[contributor_id].append({
                "timestamp": self.model.steps,
                "values": core_values.copy(),
                "character_level": wisdom_package.get('character_development_level', 0.0)
            })
    
    def get_system_insights(self) -> Dict[str, Any]:
        """Get current system insights and learning progress."""
        generational_wisdom_count = len(getattr(self, 'generational_wisdom', []))
        
        return {
            "total_observations": len(self.interaction_history),
            "patterns_learned": len(self.wisdom_accumulation),
            "social_insights": len(self.social_insights),
            "generational_wisdom_received": generational_wisdom_count,
            "learning_progress": min(1.0, len(self.wisdom_accumulation) / 100.0),
            "pattern_recognition": self.pattern_recognition()
        }


class SocialKnowledgeKeeper(KnowledgeKeeper):
    """
    Specialized Knowledge Keeper for social dynamics.
    
    Foundation for future dual LLM architecture focusing on
    relationship analysis and social intelligence.
    """
    
    def __init__(self, model):
        """Initialize Social Knowledge Keeper."""
        super().__init__(model)
        
        # Social-specific tracking
        self.relationship_patterns = {}
        self.communication_styles = {}
        self.conflict_resolutions = {}
        self.cooperation_successes = {}
        
        print("SocialKnowledgeKeeper initialized - specializing in social dynamics")
    
    def analyze_relationship_dynamics(self, entity1, entity2, interaction: Dict):
        """
        Analyze relationship dynamics between entities.
        
        Args:
            entity1: First entity in relationship
            entity2: Second entity in relationship
            interaction (dict): Interaction data
        """
        relationship_key = f"{entity1.unique_id}_{entity2.unique_id}"
        
        if relationship_key not in self.relationship_patterns:
            self.relationship_patterns[relationship_key] = {
                "interaction_count": 0,
                "positive_interactions": 0,
                "trust_development": [],
                "communication_quality": [],
                "cooperation_instances": 0
            }
        
        pattern = self.relationship_patterns[relationship_key]
        pattern["interaction_count"] += 1
        
        # Analyze interaction quality
        quality = interaction.get("quality", 0.5)
        if quality > 0.6:
            pattern["positive_interactions"] += 1
        
        pattern["communication_quality"].append(
            interaction.get("communication_quality", 0.5)
        )
        
        if interaction.get("cooperative", False):
            pattern["cooperation_instances"] += 1


class IndividualKnowledgeKeeper(KnowledgeKeeper):
    """
    Specialized Knowledge Keeper for individual development.
    
    Foundation for future dual LLM architecture focusing on
    personal growth and individual wisdom.
    """
    
    def __init__(self, model):
        """Initialize Individual Knowledge Keeper."""
        super().__init__(model)
        
        # Individual-specific tracking
        self.growth_patterns = {}
        self.learning_styles = {}
        self.motivation_patterns = {}
        self.skill_development = {}
        
        print("IndividualKnowledgeKeeper initialized - specializing in individual growth")
    
    def track_individual_growth(self, entity, growth_data: Dict):
        """
        Track individual growth patterns and development.
        
        Args:
            entity: Entity whose growth to track
            growth_data (dict): Growth and development data
        """
        entity_id = entity.unique_id
        
        if entity_id not in self.growth_patterns:
            self.growth_patterns[entity_id] = {
                "skills_acquired": [],
                "challenges_overcome": [],
                "learning_events": [],
                "motivation_changes": [],
                "wisdom_milestones": []
            }
        
        pattern = self.growth_patterns[entity_id]
        
        # Track different types of growth
        growth_type = growth_data.get("type", "general")
        if growth_type == "skill":
            pattern["skills_acquired"].append(growth_data)
        elif growth_type == "challenge":
            pattern["challenges_overcome"].append(growth_data)
        elif growth_type == "learning":
            pattern["learning_events"].append(growth_data)
        elif growth_type == "motivation":
            pattern["motivation_changes"].append(growth_data)
        elif growth_type == "wisdom":
            pattern["wisdom_milestones"].append(growth_data)
