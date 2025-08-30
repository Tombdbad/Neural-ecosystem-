"""
Knowledge Keeper systems for symbiotic learning and guidance.
Mesa 3.2.0 compatible implementation with foundation for dual LLM architecture.
"""

import json
import numpy as np
import time
import ollama
from typing import Dict, List, Any, Optional
from collections import defaultdict, deque


class SocialKnowledgeKeeper:
    """
    Social Dynamics Knowledge Keeper with Dual LLM Architecture.
    
    Implements:
    - Social prefrontal cortex (3B) for relationship analysis
    - Social limbic system (3B) for emotions/trust
    - Symbiotic learning from entities
    - Pattern recognition for social dynamics
    - Gentle guidance and cross-talk integration
    - Temporal pattern recognition over months
    """
    
    def __init__(self, model=None, model_name: str = "llama3.2:3b"):
        """Initialize the Social Knowledge Keeper with dual LLM architecture."""
        self.model = model
        self.model_name = model_name
        self.social_prefrontal_cortex = None  # For relationship analysis
        self.social_limbic_system = None      # For emotions/trust
        
        # Social dynamics tracking
        self.relationship_patterns = defaultdict(list)
        self.emotional_patterns = defaultdict(list)
        self.trust_patterns = defaultdict(list)
        self.conflict_patterns = defaultdict(list)
        
        # Temporal tracking (simulated months)
        self.temporal_window = deque(maxlen=12)  # 12 "months" of data
        self.pattern_history = defaultdict(deque)
        
        # Learning metrics
        self.symbiotic_learning_score = 0.0
        self.pattern_recognition_accuracy = 0.0
        self.guidance_effectiveness = 0.0
        
        # Cross-talk integration
        self.cross_talk_buffer = []
        self.integrated_insights = []
        
        # Initialize LLM systems
        self._initialize_llm_systems()
        
        print("SocialKnowledgeKeeper initialized with dual LLM architecture")
    
    def _initialize_llm_systems(self):
        """Initialize the dual LLM systems for social dynamics."""
        try:
            # Check if Ollama is available and model exists
            available_models = ollama.list()
            model_names = [model['name'] for model in available_models.get('models', [])]
            
            if self.model_name not in model_names:
                print(f"Model {self.model_name} not found. Available models: {model_names}")
                print("Using fallback simulation mode for LLM systems")
                self._use_simulation_mode = True
            else:
                self._use_simulation_mode = False
                print(f"LLM systems initialized with {self.model_name}")
                
        except Exception as e:
            print(f"Ollama initialization error: {e}")
            print("Using simulation mode for LLM systems")
            self._use_simulation_mode = True
    
    def symbiotic_learning(self, entities: List[Any]) -> Dict[str, Any]:
        """
        Learn from entity interactions and social dynamics.
        
        Args:
            entities: List of AutonomousBeing entities
            
        Returns:
            Dict containing learning insights and patterns
        """
        learning_insights = {
            'relationship_insights': [],
            'emotional_insights': [],
            'trust_insights': [],
            'conflict_insights': [],
            'learning_score': 0.0
        }
        
        try:
            # Collect social interaction data
            for entity in entities:
                if hasattr(entity, 'communication_system'):
                    comm_data = entity.communication_system.get_communication_state()
                    
                    # Track relationship patterns
                    self._track_relationship_patterns(entity.unique_id, comm_data)
                    
                    # Track emotional patterns
                    self._track_emotional_patterns(entity.unique_id, comm_data)
                    
                    # Track trust patterns
                    self._track_trust_patterns(entity.unique_id, comm_data)
            
            # Analyze patterns with dual LLM
            relationship_analysis = self._analyze_relationships(entities)
            emotional_analysis = self._analyze_emotions(entities)
            
            # Cross-talk integration
            integrated_insights = self._cross_talk_integration(
                relationship_analysis, emotional_analysis
            )
            
            # Update learning score
            self.symbiotic_learning_score = self._calculate_learning_score(entities)
            
            learning_insights.update({
                'relationship_insights': relationship_analysis,
                'emotional_insights': emotional_analysis,
                'integrated_insights': integrated_insights,
                'learning_score': self.symbiotic_learning_score
            })
            
        except Exception as e:
            print(f"Symbiotic learning error: {e}")
            learning_insights['learning_score'] = max(0, self.symbiotic_learning_score - 0.1)
        
        return learning_insights
    
    def pattern_recognition(self, time_step: int) -> Dict[str, Any]:
        """
        Recognize patterns in social dynamics over time.
        
        Args:
            time_step: Current simulation time step
            
        Returns:
            Dict containing recognized patterns and predictions
        """
        patterns = {
            'emerging_patterns': [],
            'stable_patterns': [],
            'declining_patterns': [],
            'predictions': [],
            'recognition_accuracy': 0.0
        }
        
        try:
            # Convert time steps to simulated months
            simulated_month = time_step // 30  # 30 steps = 1 month
            
            # Update temporal window
            current_data = self._collect_current_social_data()
            self.temporal_window.append({
                'month': simulated_month,
                'data': current_data,
                'timestamp': time_step
            })
            
            # Analyze patterns across time
            if len(self.temporal_window) >= 3:  # Need at least 3 months of data
                emerging = self._identify_emerging_patterns()
                stable = self._identify_stable_patterns()
                declining = self._identify_declining_patterns()
                
                patterns.update({
                    'emerging_patterns': emerging,
                    'stable_patterns': stable,
                    'declining_patterns': declining,
                    'predictions': self._generate_predictions(),
                    'recognition_accuracy': self._calculate_pattern_accuracy()
                })
            
            self.pattern_recognition_accuracy = patterns['recognition_accuracy']
            
        except Exception as e:
            print(f"Pattern recognition error: {e}")
            patterns['recognition_accuracy'] = max(0, self.pattern_recognition_accuracy - 0.05)
        
        return patterns
    
    def gentle_guidance(self, entities: List[Any], patterns: Dict[str, Any]) -> Dict[str, Any]:
        """
        Provide gentle guidance based on observed patterns.
        
        Args:
            entities: List of AutonomousBeing entities
            patterns: Recognized social patterns
            
        Returns:
            Dict containing guidance suggestions and effectiveness metrics
        """
        guidance = {
            'suggestions': [],
            'interventions': [],
            'support_recommendations': [],
            'effectiveness_score': 0.0
        }
        
        try:
            # Generate context-aware guidance
            for entity in entities:
                entity_guidance = self._generate_entity_guidance(entity, patterns)
                guidance['suggestions'].extend(entity_guidance)
            
            # Generate community-level interventions
            community_interventions = self._generate_community_interventions(patterns)
            guidance['interventions'] = community_interventions
            
            # Generate support recommendations
            support_recs = self._generate_support_recommendations(entities, patterns)
            guidance['support_recommendations'] = support_recs
            
            # Calculate effectiveness
            effectiveness = self._calculate_guidance_effectiveness(entities)
            guidance['effectiveness_score'] = effectiveness
            self.guidance_effectiveness = effectiveness
            
        except Exception as e:
            print(f"Gentle guidance error: {e}")
            guidance['effectiveness_score'] = max(0, self.guidance_effectiveness - 0.1)
        
        return guidance
    
    def _track_relationship_patterns(self, entity_id: int, comm_data: Dict[str, Any]):
        """Track relationship development patterns for an entity."""
        pattern_data = {
            'entity_id': entity_id,
            'trust_level': comm_data.get('trust_level', 0.5),
            'authenticity': comm_data.get('authenticity', 0.5),
            'empathy': comm_data.get('empathy', 0.5),
            'messages_sent': comm_data.get('messages_sent', 0),
            'messages_received': comm_data.get('messages_received', 0),
            'timestamp': time.time()
        }
        
        self.relationship_patterns[entity_id].append(pattern_data)
        
        # Keep only recent patterns (last 100 entries)
        if len(self.relationship_patterns[entity_id]) > 100:
            self.relationship_patterns[entity_id].pop(0)
    
    def _track_emotional_patterns(self, entity_id: int, comm_data: Dict[str, Any]):
        """Track emotional development patterns for an entity."""
        pattern_data = {
            'entity_id': entity_id,
            'emotional_resonance': comm_data.get('emotional_resonance', 0.0),
            'conflict_resolution': comm_data.get('conflict_resolution_success_rate', 0.0),
            'clarity': comm_data.get('clarity', 0.5),
            'timestamp': time.time()
        }
        
        self.emotional_patterns[entity_id].append(pattern_data)
        
        # Keep only recent patterns
        if len(self.emotional_patterns[entity_id]) > 100:
            self.emotional_patterns[entity_id].pop(0)
    
    def _track_trust_patterns(self, entity_id: int, comm_data: Dict[str, Any]):
        """Track trust development patterns for an entity."""
        pattern_data = {
            'entity_id': entity_id,
            'trust_level': comm_data.get('trust_level', 0.5),
            'vulnerability_sharing': comm_data.get('authenticity', 0.5),  # Proxy for vulnerability
            'consistency_score': self._calculate_consistency_score(entity_id),
            'timestamp': time.time()
        }
        
        self.trust_patterns[entity_id].append(pattern_data)
        
        # Keep only recent patterns
        if len(self.trust_patterns[entity_id]) > 100:
            self.trust_patterns[entity_id].pop(0)
    
    def _analyze_relationships(self, entities: List[Any]) -> List[str]:
        """Analyze relationship patterns using social prefrontal cortex."""
        insights = []
        
        if self._use_simulation_mode:
            # Simulation mode analysis
            total_trust = sum(
                getattr(entity.communication_system, 'trust_level', 0.5)
                for entity in entities if hasattr(entity, 'communication_system')
            )
            avg_trust = total_trust / max(len(entities), 1)
            
            if avg_trust > 0.7:
                insights.append("Strong trust networks are forming in the community")
            elif avg_trust > 0.5:
                insights.append("Moderate trust levels observed, with room for growth")
            else:
                insights.append("Trust development appears to need support")
            
            # Add more relationship insights
            insights.append("Relationship patterns show natural bonding tendencies")
            insights.append("Communication authenticity levels are developing positively")
            
        else:
            # Use actual LLM for relationship analysis
            try:
                relationship_prompt = self._create_relationship_analysis_prompt(entities)
                response = ollama.generate(model=self.model_name, prompt=relationship_prompt)
                insights = self._parse_llm_insights(response['response'])
            except Exception as e:
                print(f"LLM relationship analysis error: {e}")
                insights = ["Relationship analysis temporarily using simplified mode"]
        
        return insights
    
    def _analyze_emotions(self, entities: List[Any]) -> List[str]:
        """Analyze emotional patterns using social limbic system."""
        insights = []
        
        if self._use_simulation_mode:
            # Simulation mode analysis
            total_resonance = sum(
                getattr(entity.communication_system, 'emotional_resonance', 0.0)
                for entity in entities if hasattr(entity, 'communication_system')
            )
            avg_resonance = total_resonance / max(len(entities), 1)
            
            if avg_resonance > 0.3:
                insights.append("Emotional resonance is developing well between entities")
            else:
                insights.append("Emotional connections could benefit from support")
            
            # Add more emotional insights
            insights.append("Empathy levels show natural compassionate development")
            insights.append("Conflict resolution patterns indicate healthy emotional processing")
            
        else:
            # Use actual LLM for emotional analysis
            try:
                emotional_prompt = self._create_emotional_analysis_prompt(entities)
                response = ollama.generate(model=self.model_name, prompt=emotional_prompt)
                insights = self._parse_llm_insights(response['response'])
            except Exception as e:
                print(f"LLM emotional analysis error: {e}")
                insights = ["Emotional analysis temporarily using simplified mode"]
        
        return insights
    
    def _cross_talk_integration(self, relationship_analysis: List[str], 
                               emotional_analysis: List[str]) -> List[str]:
        """Integrate insights from both LLM systems."""
        integrated = []
        
        # Combine relationship and emotional insights
        if relationship_analysis and emotional_analysis:
            integrated.append(
                "Social dynamics show alignment between relationship development and emotional growth"
            )
            
            # Look for complementary patterns
            if "trust" in str(relationship_analysis).lower() and "empathy" in str(emotional_analysis).lower():
                integrated.append(
                    "Trust and empathy are developing synergistically"
                )
            
            # Generate meta-insights
            integrated.append(
                "Cross-system analysis reveals holistic social development"
            )
        
        self.integrated_insights.extend(integrated)
        return integrated
    
    def _collect_current_social_data(self) -> Dict[str, Any]:
        """Collect current social dynamics data for temporal analysis."""
        return {
            'relationship_count': len(self.relationship_patterns),
            'avg_trust_level': self._calculate_average_trust(),
            'communication_activity': self._calculate_communication_activity(),
            'emotional_resonance': self._calculate_average_resonance(),
            'conflict_incidents': self._count_recent_conflicts()
        }
    
    def _identify_emerging_patterns(self) -> List[str]:
        """Identify emerging patterns in recent temporal data."""
        patterns = []
        
        if len(self.temporal_window) >= 3:
            recent_data = list(self.temporal_window)[-3:]  # Last 3 months
            
            # Check for upward trends
            trust_trend = [data['data']['avg_trust_level'] for data in recent_data]
            if len(trust_trend) >= 2 and trust_trend[-1] > trust_trend[0]:
                patterns.append("Trust levels showing upward trend")
            
            activity_trend = [data['data']['communication_activity'] for data in recent_data]
            if len(activity_trend) >= 2 and activity_trend[-1] > activity_trend[0]:
                patterns.append("Communication activity increasing")
        
        return patterns
    
    def _identify_stable_patterns(self) -> List[str]:
        """Identify stable patterns in temporal data."""
        patterns = []
        
        if len(self.temporal_window) >= 6:  # Need 6 months for stability
            # Check for consistency
            trust_levels = [data['data']['avg_trust_level'] for data in self.temporal_window]
            trust_variance = np.var(trust_levels)
            
            if trust_variance < 0.01:  # Low variance indicates stability
                patterns.append("Trust levels showing stable consistency")
            
            # Check for sustained communication
            comm_levels = [data['data']['communication_activity'] for data in self.temporal_window]
            if all(level > 0.5 for level in comm_levels):
                patterns.append("Sustained healthy communication patterns")
        
        return patterns
    
    def _identify_declining_patterns(self) -> List[str]:
        """Identify declining patterns that may need attention."""
        patterns = []
        
        if len(self.temporal_window) >= 3:
            recent_data = list(self.temporal_window)[-3:]
            
            # Check for downward trends
            resonance_trend = [data['data']['emotional_resonance'] for data in recent_data]
            if len(resonance_trend) >= 2 and resonance_trend[-1] < resonance_trend[0] * 0.8:
                patterns.append("Emotional resonance may need support")
        
        return patterns
    
    def _generate_predictions(self) -> List[str]:
        """Generate predictions based on temporal patterns."""
        predictions = []
        
        if len(self.temporal_window) >= 3:
            # Simple trend-based predictions
            predictions.append("Social dynamics likely to continue current trajectory")
            predictions.append("Trust development expected to strengthen over time")
            predictions.append("Communication patterns should stabilize further")
        
        return predictions
    
    def _calculate_pattern_accuracy(self) -> float:
        """Calculate pattern recognition accuracy."""
        # Simplified accuracy calculation
        base_accuracy = 0.7
        
        # Adjust based on data quality
        if len(self.temporal_window) >= 6:
            base_accuracy += 0.1
        if len(self.temporal_window) >= 12:
            base_accuracy += 0.1
        
        return min(base_accuracy, 0.95)
    
    def _generate_entity_guidance(self, entity: Any, patterns: Dict[str, Any]) -> List[str]:
        """Generate guidance for individual entities."""
        guidance = []
        
        if hasattr(entity, 'communication_system'):
            comm_state = entity.communication_system.get_communication_state()
            
            # Trust-based guidance
            if comm_state.get('trust_level', 0.5) < 0.6:
                guidance.append(f"Entity {entity.unique_id}: Consider more consistent interactions to build trust")
            
            # Authenticity guidance
            if comm_state.get('authenticity', 0.5) < 0.7:
                guidance.append(f"Entity {entity.unique_id}: Authentic expression could enhance relationships")
        
        return guidance
    
    def _generate_community_interventions(self, patterns: Dict[str, Any]) -> List[str]:
        """Generate community-level interventions."""
        interventions = []
        
        # Based on declining patterns
        if patterns.get('declining_patterns'):
            interventions.append("Community social activities could strengthen bonds")
            interventions.append("Facilitate more structured interaction opportunities")
        
        # Based on emerging patterns
        if patterns.get('emerging_patterns'):
            interventions.append("Support emerging positive social trends")
        
        return interventions
    
    def _generate_support_recommendations(self, entities: List[Any], 
                                        patterns: Dict[str, Any]) -> List[str]:
        """Generate support recommendations for the community."""
        recommendations = []
        
        # Communication support
        recommendations.append("Encourage active listening practices")
        recommendations.append("Provide conflict resolution skill development")
        recommendations.append("Foster empathy-building activities")
        
        # Trust-building support
        recommendations.append("Create opportunities for vulnerability sharing")
        recommendations.append("Establish consistency in community interactions")
        
        return recommendations
    
    def _calculate_guidance_effectiveness(self, entities: List[Any]) -> float:
        """Calculate the effectiveness of guidance provided."""
        # Simplified effectiveness calculation
        effectiveness = 0.6  # Base effectiveness
        
        # Adjust based on community health
        if entities:
            avg_trust = sum(
                getattr(entity.communication_system, 'trust_level', 0.5)
                for entity in entities if hasattr(entity, 'communication_system')
            ) / len(entities)
            
            effectiveness += (avg_trust - 0.5) * 0.4  # Scale by trust improvement
        
        return max(0.0, min(effectiveness, 1.0))
    
    def _calculate_learning_score(self, entities: List[Any]) -> float:
        """Calculate symbiotic learning score."""
        # Base learning score
        learning_score = 0.5
        
        # Adjust based on data richness
        pattern_richness = len(self.relationship_patterns) / max(len(entities), 1)
        learning_score += min(pattern_richness * 0.1, 0.3)
        
        # Adjust based on temporal depth
        temporal_depth = len(self.temporal_window) / 12.0  # Normalize to year
        learning_score += min(temporal_depth * 0.2, 0.2)
        
        return max(0.0, min(learning_score, 1.0))
    
    def _calculate_consistency_score(self, entity_id: int) -> float:
        """Calculate consistency score for an entity."""
        if entity_id not in self.relationship_patterns:
            return 0.5
        
        patterns = self.relationship_patterns[entity_id]
        if len(patterns) < 2:
            return 0.5
        
        # Calculate variance in trust levels as proxy for consistency
        trust_levels = [p['trust_level'] for p in patterns[-10:]]  # Last 10 interactions
        variance = np.var(trust_levels) if len(trust_levels) > 1 else 0
        
        # Lower variance = higher consistency
        consistency = max(0.0, 1.0 - variance * 2)
        return consistency
    
    def _calculate_average_trust(self) -> float:
        """Calculate average trust level across all entities."""
        all_trust_levels = []
        for patterns in self.relationship_patterns.values():
            if patterns:
                recent_trust = patterns[-1]['trust_level']
                all_trust_levels.append(recent_trust)
        
        return np.mean(all_trust_levels) if all_trust_levels else 0.5
    
    def _calculate_communication_activity(self) -> float:
        """Calculate communication activity level."""
        all_messages = []
        for patterns in self.relationship_patterns.values():
            if patterns:
                recent_messages = patterns[-1]['messages_sent'] + patterns[-1]['messages_received']
                all_messages.append(recent_messages)
        
        return min(np.mean(all_messages) / 10.0, 1.0) if all_messages else 0.0
    
    def _calculate_average_resonance(self) -> float:
        """Calculate average emotional resonance."""
        all_resonance = []
        for patterns in self.emotional_patterns.values():
            if patterns:
                recent_resonance = patterns[-1]['emotional_resonance']
                all_resonance.append(recent_resonance)
        
        return np.mean(all_resonance) if all_resonance else 0.0
    
    def _count_recent_conflicts(self) -> int:
        """Count recent conflict incidents."""
        conflicts = 0
        for patterns in self.emotional_patterns.values():
            if patterns:
                recent_conflict = patterns[-1]['conflict_resolution']
                if recent_conflict < 0.5:  # Low resolution rate indicates conflicts
                    conflicts += 1
        
        return conflicts
    
    def _create_relationship_analysis_prompt(self, entities: List[Any]) -> str:
        """Create prompt for LLM relationship analysis."""
        entity_count = len(entities)
        return f"""
        Analyze the social relationships in a community of {entity_count} autonomous beings.
        Focus on trust development, communication patterns, and relationship depth.
        Provide 2-3 brief insights about relationship dynamics.
        Keep insights positive and constructive.
        """
    
    def _create_emotional_analysis_prompt(self, entities: List[Any]) -> str:
        """Create prompt for LLM emotional analysis."""
        entity_count = len(entities)
        return f"""
        Analyze the emotional dynamics in a community of {entity_count} autonomous beings.
        Focus on empathy development, emotional resonance, and conflict resolution.
        Provide 2-3 brief insights about emotional patterns.
        Keep insights supportive and growth-oriented.
        """
    
    def _parse_llm_insights(self, response: str) -> List[str]:
        """Parse LLM response into individual insights."""
        # Simple parsing - split by sentences and clean up
        insights = [insight.strip() for insight in response.split('.') if insight.strip()]
        return insights[:3]  # Limit to top 3 insights
    
    def get_social_knowledge_state(self) -> Dict[str, Any]:
        """Get current state of social knowledge system."""
        return {
            'symbiotic_learning_score': self.symbiotic_learning_score,
            'pattern_recognition_accuracy': self.pattern_recognition_accuracy,
            'guidance_effectiveness': self.guidance_effectiveness,
            'relationship_patterns_count': len(self.relationship_patterns),
            'emotional_patterns_count': len(self.emotional_patterns),
            'trust_patterns_count': len(self.trust_patterns),
            'temporal_data_months': len(self.temporal_window),
            'integrated_insights_count': len(self.integrated_insights),
            'cross_talk_buffer_size': len(self.cross_talk_buffer),
            'llm_mode': 'simulation' if self._use_simulation_mode else 'ollama'
        }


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
    
    def pattern_recognition(self, time_step: int = None) -> Dict[str, Any]:
        """
        Recognize emerging patterns in the ecosystem.
        
        Args:
            time_step (int, optional): Current simulation time step
        
        Returns:
            dict: Recognized patterns and insights
        """
        patterns = {
            "behavioral_patterns": {},
            "social_patterns": {},
            "temporal_patterns": {},
            "emergence_indicators": {}
        }
        
        # Use time_step if provided, otherwise use model steps
        current_step = time_step if time_step is not None else (self.model.steps if hasattr(self.model, 'steps') else 0)
        
        # Analyze behavioral patterns
        for pattern_key, data in self.wisdom_accumulation.items():
            if data["frequency"] > 5:  # Significant pattern
                patterns["behavioral_patterns"][pattern_key] = {
                    "frequency": data["frequency"],
                    "success_rate": data["success_rate"],
                    "reliability": min(1.0, data["frequency"] / 20.0),
                    "last_observed": current_step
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
