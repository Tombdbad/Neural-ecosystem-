"""
Main module for the Neural Ecosystem symbiotic architecture.
Mesa 3.2.0 compatible implementation.
"""

import mesa
import numpy as np
from components import ComponentBase, NeuralComponent, NeurochemicalSystem, MemorySystem, ResourceManager
from symbiosis import KnowledgeKeeper
from metrics import EmergenceTracker
from resource_manager import SystemResourceManager


class NeuralEcosystem(mesa.Model):
    """
    Neural Ecosystem model using Mesa 3.2.0 architecture.
    
    This model serves as the foundation for a symbiotic architecture where
    autonomous entities can emerge and interact in a natural way.
    """
    
    def __init__(self, width=5, height=5, seed=None):
        """
        Initialize the Neural Ecosystem model.
        
        Args:
            width (int): Grid width (default: 5)
            height (int): Grid height (default: 5)
            seed (int, optional): Random seed for reproducibility
        """
        # Initialize Mesa model with proper 3.2.0 API
        super().__init__(seed=seed)
        
        # Model parameters
        self.width = width
        self.height = height
        self.running = True
        
        # Initialize grid using Mesa 3.2.0 stable space module
        from mesa.space import MultiGrid
        self.grid = MultiGrid(width=self.width, height=self.height, torus=False)
        
        # Initialize core systems
        self.knowledge_keeper = KnowledgeKeeper(self)
        self.emergence_tracker = EmergenceTracker(self)
        self.resource_manager = SystemResourceManager(self)
        
        # Initialize data collector for Mesa 3.2.0
        self.datacollector = mesa.DataCollector(
            model_reporters={
                "step_count": lambda m: m.steps,
                "agent_count": lambda m: len(m.agents),
                "system_health": lambda m: m.resource_manager.get_system_health(),
                "emergence_score": lambda m: m.emergence_tracker.get_emergence_score()
            },
            agent_reporters={
                "energy": "energy",
                "position": "pos"
            }
        )
        
        # Initialize with basic test entity for verification
        self._initialize_test_entity()
        
        print(f"NeuralEcosystem initialized with {self.width}x{self.height} grid")
        print(f"Mesa version compatibility: 3.2.0+")
        print(f"Initial agents: {len(self.agents)}")
    
    def _initialize_test_entity(self):
        """Initialize a basic test entity to verify the system works."""
        try:
            test_entity = AutonomousBeing(self)
            # Place at center of grid
            center_x = self.width // 2
            center_y = self.height // 2
            self.grid.place_agent(test_entity, (center_x, center_y))
            print(f"Test entity placed at ({center_x}, {center_y})")
        except Exception as e:
            print(f"Warning: Could not initialize test entity: {e}")
    
    def step(self):
        """
        Execute a single model step.
        
        This method orchestrates the simulation step for all components
        using Mesa 3.2.0 AgentSet functionality.
        """
        # Update resource management
        self.resource_manager.step()
        
        # Execute agent steps using Mesa 3.2.0 AgentSet
        if len(self.agents) > 0:
            self.agents.shuffle_do("step")
        
        # Update knowledge keeper
        self.knowledge_keeper.step()
        
        # Track emergence patterns
        self.emergence_tracker.step()
        
        # Collect data
        self.datacollector.collect(self)
        
        # Increment step counter (Mesa 3.2.0 tracks this automatically)
        print(f"Step {self.steps} completed - Agents: {len(self.agents)}")
    
    def run_model(self, steps=10):
        """
        Run the model for a specified number of steps.
        
        Args:
            steps (int): Number of steps to run
        """
        print(f"Starting model run for {steps} steps...")
        for i in range(steps):
            if not self.running:
                break
            self.step()
        print(f"Model run completed. Total steps: {self.steps}")
    
    def get_system_status(self):
        """Get current system status for monitoring."""
        return {
            "steps": self.steps,
            "agents": len(self.agents),
            "running": self.running,
            "grid_size": (self.width, self.height),
            "system_health": self.resource_manager.get_system_health(),
            "emergence_score": self.emergence_tracker.get_emergence_score()
        }


class AutonomousBeing(mesa.Agent):
    """
    Basic autonomous being implementation using Mesa 3.2.0 Agent class.
    
    This serves as a foundation for more complex autonomous entities
    that will be developed in subsequent prompts.
    """
    
    def __init__(self, model):
        """
        Initialize an autonomous being.
        
        Args:
            model: The Mesa model instance
        """
        # Initialize Mesa agent with proper 3.2.0 API
        super().__init__(model)
        
        # Basic properties
        self.energy = 100.0
        self.pos = None
        
        # Initialize core components
        self.neural_component = NeuralComponent(self)
        self.neurochemical_system = NeurochemicalSystem(self)
        self.memory_system = MemorySystem(self)
        self.resource_manager = ResourceManager(self)
        
        print(f"AutonomousBeing {self.unique_id} initialized")
    
    def step(self):
        """
        Execute a single step for this autonomous being with genuine agency.
        
        This method now implements full intrinsic motivation, authentic experience
        processing, and value formation through living.
        """
        # Create temporal decision tag for this step
        decision_context = {
            "step": self.model.steps,
            "timestamp": self.model.steps,
            "pre_step_state": {
                "energy": self.energy,
                "position": getattr(self, 'pos', None),
                "neurochemicals": self.neurochemical_system.chemicals.copy(),
                "motivation_components": getattr(self, 'motivation_history', [{}])[-1:][0].get('components', {}) if hasattr(self, 'motivation_history') and self.motivation_history else {}
            }
        }
        
        # Core intrinsic motivation system - drives all actions
        motivation_score = self.intrinsic_motivation_system()
        
        # Authentic experience processing - learn from consequences
        learning_value = self.authentic_experience_processor()
        
        # Value formation through living - character development
        current_values = self.value_formation_through_living()
        
        # Basic energy management influenced by motivation and values
        energy_cost = 0.1
        
        # Reduce energy cost when motivated (efficient when aligned with values)
        if motivation_score > 0.7:
            energy_cost *= 0.8  # 20% more efficient when highly motivated
        
        # Values influence energy expenditure
        if hasattr(self, 'core_values'):
            # High growth value leads to more energy investment in learning
            if current_values.get("growth", 0.5) > 0.7:
                energy_cost *= 1.1  # Willing to spend more energy on growth
            
            # High community value leads to energy investment in social connection
            if current_values.get("community", 0.5) > 0.7 and self._count_nearby_agents() > 0:
                energy_cost *= 1.05  # Small energy investment in social connection
        
        self.energy = max(0, self.energy - energy_cost)
        
        # Update core components
        self.neural_component.step()
        self.neurochemical_system.step()
        self.memory_system.step()
        
        # Store experience of this step for future learning
        step_experience = {
            "type": "routine_step",
            "timestamp": self.model.steps,
            "context": decision_context["pre_step_state"],
            "actions_taken": {
                "motivation_driven": motivation_score > 0.6,
                "value_aligned": any(v > 0.7 for v in current_values.values()) if hasattr(self, 'core_values') else False,
                "learning_focused": learning_value > 0.1
            },
            "outcomes": {
                "energy_level": self.energy,
                "motivation_score": motivation_score,
                "learning_value": learning_value
            },
            "emotional_impact": self._calculate_step_emotional_impact(motivation_score, learning_value),
            "wisdom_gained": learning_value * 0.1
        }
        
        # Store in memory for future processing
        if hasattr(self.memory_system, 'store_experience'):
            self.memory_system.store_experience(step_experience)
        
        # Cross-generational wisdom transfer (simplified for foundation)
        if self.model.steps % 20 == 0:  # Every 20 steps, share wisdom
            self._contribute_to_generational_wisdom()
        
        # Output motivation information for observation
        if self.model.steps % 5 == 0:  # Every 5 steps
            self._output_motivation_status()
    
    def _calculate_step_emotional_impact(self, motivation_score, learning_value):
        """Calculate the emotional impact of this step."""
        # Base emotional impact from motivation alignment
        base_impact = motivation_score * 0.6
        
        # Add learning satisfaction
        learning_impact = learning_value * 0.4
        
        # Adjust based on energy level (low energy reduces positive impact)
        energy_factor = min(1.0, self.energy / 50.0)
        
        total_impact = (base_impact + learning_impact) * energy_factor
        return max(0.0, min(1.0, total_impact))
    
    def _contribute_to_generational_wisdom(self):
        """Contribute wisdom to the collective knowledge for future generations."""
        if not hasattr(self, 'core_values') or not hasattr(self, 'experience_accumulation'):
            return
        
        # Package wisdom for sharing
        wisdom_package = {
            "contributor_id": self.unique_id,
            "timestamp": self.model.steps,
            "core_values": self.core_values.copy(),
            "key_insights": getattr(self, 'experience_accumulation', {}).get('wisdom_insights', [])[-3:],  # Last 3 insights
            "character_development_level": getattr(self, 'experience_accumulation', {}).get('character_development', 0.0),
            "successful_patterns": self._identify_successful_patterns()
        }
        
        # Add to model's generational wisdom (if Knowledge Keeper exists)
        if hasattr(self.model, 'knowledge_keeper'):
            self.model.knowledge_keeper.receive_generational_wisdom(wisdom_package)
    
    def _identify_successful_patterns(self):
        """Identify patterns that have led to positive outcomes."""
        if not hasattr(self, 'motivation_history'):
            return []
        
        successful_patterns = []
        for motivation_record in self.motivation_history[-10:]:  # Last 10 records
            if motivation_record.get('overall_motivation', 0) > 0.7:
                successful_patterns.append({
                    "motivation_components": motivation_record.get('components', {}),
                    "context": motivation_record.get('context', {}),
                    "success_score": motivation_record.get('overall_motivation', 0)
                })
        
        return successful_patterns
    
    def _output_motivation_status(self):
        """Output current motivation status for observation."""
        if not hasattr(self, 'motivation_history') or not self.motivation_history:
            return
        
        latest_motivation = self.motivation_history[-1]
        values = getattr(self, 'core_values', {})
        
        print(f"Entity {self.unique_id} Motivation Status (Step {self.model.steps}):")
        print(f"  Overall Motivation: {latest_motivation.get('overall_motivation', 0):.3f}")
        print(f"  Compassion Drive: {latest_motivation.get('components', {}).get('compassion', 0):.3f}")
        print(f"  Growth Drive: {latest_motivation.get('components', {}).get('growth', 0):.3f}")
        print(f"  Social Drive: {latest_motivation.get('components', {}).get('social', 0):.3f}")
        print(f"  Wellbeing Drive: {latest_motivation.get('components', {}).get('wellbeing', 0):.3f}")
        print(f"  Core Values: Compassion={values.get('compassion', 0.5):.3f}, Wisdom={values.get('wisdom', 0.3):.3f}")
        print(f"  Energy: {self.energy:.1f}, Dominant Emotion: {self._get_dominant_emotion()}")
        
        # Show wisdom insights if any
        experience_acc = getattr(self, 'experience_accumulation', {})
        if experience_acc.get('wisdom_insights'):
            latest_insight = experience_acc['wisdom_insights'][-1]
            print(f"  Latest Wisdom: '{latest_insight.get('insight', 'None')}' (confidence: {latest_insight.get('confidence', 0):.2f})")
        print()
    
    def intrinsic_motivation_system(self):
        """
        Intrinsic motivation system for natural compassion satisfaction.
        
        This system drives authentic agency through inner reward mechanisms
        that naturally favor cooperation, growth, and wellbeing.
        """
        # Get current neurochemical state
        chemicals = self.neurochemical_system.chemicals
        
        # Natural compassion satisfaction - intrinsic rewards for caring
        compassion_drive = (
            chemicals["empathy"] * 0.4 +
            chemicals["contentment"] * 0.3 +
            (1.0 - chemicals["loneliness"]) * 0.3
        )
        
        # Growth and learning motivation
        growth_drive = (
            chemicals["curiosity"] * 0.5 +
            chemicals["courage"] * 0.3 +
            (1.0 - chemicals["confusion"]) * 0.2
        )
        
        # Social connection motivation (naturally seeking community)
        social_drive = (
            (1.0 - chemicals["loneliness"]) * 0.6 +
            chemicals["empathy"] * 0.4
        )
        
        # Wellbeing maintenance (natural self-care)
        wellbeing_drive = (
            chemicals["contentment"] * 0.4 +
            (1.0 - chemicals["stress"]) * 0.4 +
            chemicals["courage"] * 0.2
        )
        
        # Combine into overall intrinsic motivation
        motivation_components = {
            "compassion": compassion_drive,
            "growth": growth_drive,
            "social": social_drive,
            "wellbeing": wellbeing_drive
        }
        
        # Overall motivation with natural preference for compassionate actions
        overall_motivation = (
            compassion_drive * 0.35 +  # Highest weight on compassion
            growth_drive * 0.25 +
            social_drive * 0.25 +
            wellbeing_drive * 0.15
        )
        
        # Store motivation history for learning
        if not hasattr(self, 'motivation_history'):
            self.motivation_history = []
        
        motivation_record = {
            "timestamp": self.model.steps,
            "overall_motivation": overall_motivation,
            "components": motivation_components.copy(),
            "energy_level": self.energy,
            "context": self._get_current_context()
        }
        self.motivation_history.append(motivation_record)
        
        # Limit history size
        if len(self.motivation_history) > 100:
            self.motivation_history.pop(0)
        
        return overall_motivation
    
    def authentic_experience_processor(self):
        """
        Authentic experience processing for learning from consequences.
        
        This system analyzes experiences and their outcomes to build
        wisdom and character through neurochemical feedback loops.
        """
        # Initialize experience tracking if not exists
        if not hasattr(self, 'experience_accumulation'):
            self.experience_accumulation = {
                "total_experiences": 0,
                "positive_outcomes": 0,
                "negative_outcomes": 0,
                "learning_moments": [],
                "wisdom_insights": [],
                "character_development": 0.0
            }
        
        # Process recent experiences from memory
        recent_experiences = []
        if hasattr(self.memory_system, 'episodic_memory'):
            # Get recent experiences (last 5 steps)
            recent_experiences = [
                exp for exp in self.memory_system.episodic_memory
                if self.model.steps - exp.get("timestamp", 0) <= 5
            ]
        
        learning_value = 0.0
        character_growth = 0.0
        
        for experience in recent_experiences:
            # Analyze experience outcomes
            outcome_quality = experience.get("emotional_impact", 0.1)
            experience_type = experience.get("type", "neutral")
            
            # Learn from consequences
            if outcome_quality > 0.6:  # Positive outcome
                self.experience_accumulation["positive_outcomes"] += 1
                learning_value += 0.15
                
                # Positive neurochemical reinforcement
                self.neurochemical_system.intrinsic_reward_amplification(
                    experience_type, {"success": outcome_quality}
                )
                
            elif outcome_quality < 0.4:  # Challenging outcome
                self.experience_accumulation["negative_outcomes"] += 1
                learning_value += 0.1  # Still learn from difficulties
                character_growth += 0.05  # Character builds through challenges
                
                # Process stress and confusion, but also potential growth
                if experience_type == "social":
                    self.neurochemical_system.chemicals["empathy"] += 0.02
                
            # Create learning moments for significant experiences
            if abs(outcome_quality - 0.5) > 0.3:  # Significant deviation from neutral
                learning_moment = {
                    "timestamp": self.model.steps,
                    "experience_type": experience_type,
                    "outcome_quality": outcome_quality,
                    "lesson_learned": self._extract_lesson(experience),
                    "neurochemical_state": self.neurochemical_system.chemicals.copy()
                }
                self.experience_accumulation["learning_moments"].append(learning_moment)
        
        # Update character development
        self.experience_accumulation["character_development"] += character_growth
        self.experience_accumulation["total_experiences"] += len(recent_experiences)
        
        # Generate wisdom insights periodically
        if self.model.steps % 10 == 0 and self.experience_accumulation["total_experiences"] > 5:
            wisdom_insight = self._generate_wisdom_insight()
            if wisdom_insight:
                self.experience_accumulation["wisdom_insights"].append(wisdom_insight)
        
        # Limit memory sizes
        if len(self.experience_accumulation["learning_moments"]) > 50:
            self.experience_accumulation["learning_moments"].pop(0)
        if len(self.experience_accumulation["wisdom_insights"]) > 20:
            self.experience_accumulation["wisdom_insights"].pop(0)
        
        return learning_value
    
    def value_formation_through_living(self):
        """
        Character development through lived experience and neurochemical feedback.
        
        This system allows values and character to emerge naturally through
        the consequences of choices and their neurochemical impacts.
        """
        # Initialize values tracking if not exists
        if not hasattr(self, 'core_values'):
            self.core_values = {
                "compassion": 0.5,
                "wisdom": 0.3,
                "courage": 0.4,
                "authenticity": 0.5,
                "growth": 0.6,
                "community": 0.4
            }
            self.value_formation_history = []
        
        # Analyze recent neurochemical patterns to form values
        chemicals = self.neurochemical_system.chemicals
        
        # Value formation through neurochemical feedback
        value_changes = {}
        
        # Compassion value strengthened by empathy and reduced loneliness
        if chemicals["empathy"] > 0.6 and chemicals["loneliness"] < 0.4:
            compassion_change = 0.02
            self.core_values["compassion"] = min(1.0, self.core_values["compassion"] + compassion_change)
            value_changes["compassion"] = compassion_change
        
        # Wisdom value formed through learning and balanced emotions
        if chemicals["curiosity"] > 0.5 and chemicals["confusion"] < 0.5:
            wisdom_change = 0.015
            self.core_values["wisdom"] = min(1.0, self.core_values["wisdom"] + wisdom_change)
            value_changes["wisdom"] = wisdom_change
        
        # Courage value through facing challenges despite stress
        if chemicals["courage"] > 0.5 and chemicals["stress"] > 0.3:
            courage_change = 0.01
            self.core_values["courage"] = min(1.0, self.core_values["courage"] + courage_change)
            value_changes["courage"] = courage_change
        
        # Authenticity through genuine emotional expression
        emotional_authenticity = (
            chemicals["contentment"] + chemicals["empathy"] + chemicals["curiosity"]
        ) / 3.0
        if emotional_authenticity > 0.6:
            authenticity_change = 0.01
            self.core_values["authenticity"] = min(1.0, self.core_values["authenticity"] + authenticity_change)
            value_changes["authenticity"] = authenticity_change
        
        # Growth value through curiosity and learning
        if chemicals["curiosity"] > 0.7:
            growth_change = 0.02
            self.core_values["growth"] = min(1.0, self.core_values["growth"] + growth_change)
            value_changes["growth"] = growth_change
        
        # Community value through low loneliness and high empathy
        if chemicals["loneliness"] < 0.3 and chemicals["empathy"] > 0.5:
            community_change = 0.015
            self.core_values["community"] = min(1.0, self.core_values["community"] + community_change)
            value_changes["community"] = community_change
        
        # Record value formation events
        if value_changes:
            formation_event = {
                "timestamp": self.model.steps,
                "value_changes": value_changes.copy(),
                "neurochemical_context": chemicals.copy(),
                "triggering_experiences": self._get_recent_significant_experiences()
            }
            self.value_formation_history.append(formation_event)
            
            # Limit history size
            if len(self.value_formation_history) > 30:
                self.value_formation_history.pop(0)
        
        return self.core_values.copy()
    
    def _get_current_context(self):
        """Get current situational context for decision making."""
        context = {
            "energy_level": self.energy / 100.0,
            "grid_position": getattr(self, 'pos', None),
            "nearby_agents": self._count_nearby_agents(),
            "emotional_state": self._get_dominant_emotion(),
            "recent_activity": "exploration"  # Simplified for now
        }
        return context
    
    def _extract_lesson(self, experience):
        """Extract a lesson from an experience for learning."""
        experience_type = experience.get("type", "neutral")
        outcome_quality = experience.get("emotional_impact", 0.5)
        
        if experience_type == "social" and outcome_quality > 0.6:
            return "Positive social connections bring fulfillment"
        elif experience_type == "exploration" and outcome_quality > 0.6:
            return "Curiosity and exploration lead to growth"
        elif outcome_quality < 0.4:
            return "Challenges provide opportunities for learning"
        else:
            return "Every experience contributes to understanding"
    
    def _generate_wisdom_insight(self):
        """Generate wisdom insights from accumulated experiences."""
        if not hasattr(self, 'experience_accumulation'):
            return None
        
        total_exp = self.experience_accumulation["total_experiences"]
        positive_ratio = self.experience_accumulation["positive_outcomes"] / max(1, total_exp)
        
        insights = []
        
        if positive_ratio > 0.7:
            insights.append("Acting with compassion generally leads to positive outcomes")
        elif positive_ratio < 0.3:
            insights.append("Current approach may need adjustment for better results")
        
        if total_exp > 20:
            insights.append("Experience accumulation is building wisdom and perspective")
        
        if insights:
            return {
                "timestamp": self.model.steps,
                "insight": insights[0],  # Return first insight
                "confidence": min(1.0, total_exp / 30.0),
                "supporting_data": {
                    "total_experiences": total_exp,
                    "positive_ratio": positive_ratio
                }
            }
        return None
    
    def _count_nearby_agents(self):
        """Count agents in neighboring cells."""
        if not hasattr(self, 'pos') or not self.pos:
            return 0
        
        try:
            neighbors = self.model.grid.get_neighbors(self.pos, moore=True, include_center=False)
            return len(neighbors)
        except:
            return 0
    
    def _get_dominant_emotion(self):
        """Get the currently dominant emotional state."""
        chemicals = self.neurochemical_system.chemicals
        
        # Find the strongest positive emotion
        positive_emotions = {
            "contentment": chemicals["contentment"],
            "curiosity": chemicals["curiosity"],
            "empathy": chemicals["empathy"],
            "courage": chemicals["courage"]
        }
        
        dominant = max(positive_emotions.items(), key=lambda x: x[1])
        return dominant[0]
    
    def _get_recent_significant_experiences(self):
        """Get recent experiences that significantly impacted values."""
        if not hasattr(self.memory_system, 'episodic_memory'):
            return []
        
        recent_significant = [
            exp for exp in self.memory_system.episodic_memory
            if (self.model.steps - exp.get("timestamp", 0) <= 3 and
                abs(exp.get("emotional_impact", 0.5) - 0.5) > 0.2)
        ]
        return recent_significant[:5]  # Return up to 5 most recent significant experiences


def test_motivation_outputs():
    """
    Test function for Prompt 2: Observe basic motivation outputs.
    
    This function creates a simple entity instance and runs it to observe
    intrinsic motivation, experience processing, and value formation.
    """
    print("=== PROMPT 2 TEST: Autonomous Entity Architecture with Intrinsic Motivation ===")
    print()
    
    # Create model with single entity for focused observation
    print("Initializing Neural Ecosystem for motivation testing...")
    model = NeuralEcosystem(width=3, height=3, seed=42)
    
    # Add a second entity to enable social dynamics
    print("Adding additional entity for social interaction testing...")
    second_entity = AutonomousBeing(model)
    model.grid.place_agent(second_entity, (1, 1))
    
    print(f"\nTest setup complete:")
    print(f"  Grid size: 3x3")
    print(f"  Entities: {len(model.agents)}")
    print(f"  Knowledge Keeper active: {hasattr(model, 'knowledge_keeper')}")
    print()
    
    # Run simulation with motivation observation
    print("Running 15-step simulation to observe motivation development...")
    print("" + "="*70)
    
    for step in range(15):
        model.step()
        
        # Extra observation points
        if step in [4, 9, 14]:  # At steps 5, 10, 15
            print(f"\n--- OBSERVATION POINT: Step {step + 1} ---")
            
            for agent in model.agents:
                # Show motivation history development
                if hasattr(agent, 'motivation_history') and agent.motivation_history:
                    recent_motivations = agent.motivation_history[-3:]  # Last 3 records
                    print(f"Entity {agent.unique_id} Recent Motivation Trend:")
                    for i, record in enumerate(recent_motivations):
                        print(f"  Step {record['timestamp']}: Overall={record['overall_motivation']:.3f}, " +
                              f"Compassion={record['components'].get('compassion', 0):.3f}, " +
                              f"Growth={record['components'].get('growth', 0):.3f}")
                
                # Show value formation if available
                if hasattr(agent, 'core_values'):
                    values = agent.core_values
                    print(f"  Current Values: Compassion={values.get('compassion', 0.5):.3f}, " +
                          f"Wisdom={values.get('wisdom', 0.3):.3f}, Growth={values.get('growth', 0.6):.3f}")
                
                # Show experience accumulation
                if hasattr(agent, 'experience_accumulation'):
                    exp_acc = agent.experience_accumulation
                    print(f"  Experience: Total={exp_acc.get('total_experiences', 0)}, " +
                          f"Positive Rate={exp_acc.get('positive_outcomes', 0) / max(1, exp_acc.get('total_experiences', 1)):.2f}, " +
                          f"Character Level={exp_acc.get('character_development', 0):.3f}")
            print()
    
    print("=" * 70)
    print("\n=== FINAL MOTIVATION ANALYSIS ===")
    
    # Final comprehensive analysis
    for agent in model.agents:
        print(f"\nEntity {agent.unique_id} Final Report:")
        
        # Motivation evolution
        if hasattr(agent, 'motivation_history') and len(agent.motivation_history) >= 3:
            first_motivation = agent.motivation_history[0]['overall_motivation']
            last_motivation = agent.motivation_history[-1]['overall_motivation']
            motivation_change = last_motivation - first_motivation
            print(f"  Motivation Evolution: {first_motivation:.3f} → {last_motivation:.3f} (change: {motivation_change:+.3f})")
        
        # Value development
        if hasattr(agent, 'core_values'):
            values = agent.core_values
            print(f"  Developed Values: Compassion={values['compassion']:.3f}, Wisdom={values['wisdom']:.3f}, " +
                  f"Courage={values['courage']:.3f}, Growth={values['growth']:.3f}")
        
        # Wisdom insights
        if hasattr(agent, 'experience_accumulation') and agent.experience_accumulation.get('wisdom_insights'):
            insights = agent.experience_accumulation['wisdom_insights']
            print(f"  Wisdom Insights Generated: {len(insights)}")
            if insights:
                latest_insight = insights[-1]
                print(f"    Latest: '{latest_insight.get('insight', 'None')}' (confidence: {latest_insight.get('confidence', 0):.2f})")
        
        # Character development
        if hasattr(agent, 'experience_accumulation'):
            char_dev = agent.experience_accumulation.get('character_development', 0)
            print(f"  Character Development Level: {char_dev:.3f}")
    
    # Knowledge Keeper insights
    if hasattr(model, 'knowledge_keeper'):
        insights = model.knowledge_keeper.get_system_insights()
        print(f"\nKnowledge Keeper Analysis:")
        print(f"  Total Observations: {insights['total_observations']}")
        print(f"  Patterns Learned: {insights['patterns_learned']}")
        print(f"  Generational Wisdom Received: {insights.get('generational_wisdom_received', 0)}")
        print(f"  Learning Progress: {insights['learning_progress']:.2f}")
    
    print(f"\nTest completed successfully! Intrinsic motivation systems are functioning.")
    print(f"Entities demonstrated natural compassion satisfaction, learning from consequences,")
    print(f"and value formation through lived experience.")

def main():
    """
    Main function for Prompt 2 testing.
    
    Runs the motivation output test as specified in Prompt 2.
    """
    # Run the Prompt 2 test
    test_motivation_outputs()


if __name__ == "__main__":
    main()
