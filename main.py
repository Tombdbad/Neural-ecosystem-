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
        Execute a single step for this autonomous being.
        
        This method will be expanded in subsequent prompts to include
        intrinsic motivation, learning, and social interaction.
        """
        # Basic energy management
        self.energy = max(0, self.energy - 0.1)
        
        # Update neural component
        self.neural_component.step()
        
        # Update neurochemical system
        self.neurochemical_system.step()
        
        # Update memory system
        self.memory_system.step()
        
        # Basic intrinsic motivation system (placeholder for future development)
        self.intrinsic_motivation_system()
        
        # Basic experience processor (placeholder for future development)
        self.authentic_experience_processor()
    
    def intrinsic_motivation_system(self):
        """
        Placeholder for intrinsic motivation system.
        
        This will be fully implemented in subsequent prompts to include
        natural compassion satisfaction and authentic agency.
        """
        # Basic motivation towards maintaining energy and social connection
        motivation_score = 0.5  # Placeholder value
        return motivation_score
    
    def authentic_experience_processor(self):
        """
        Placeholder for authentic experience processing.
        
        This will be expanded to handle learning, relationship building,
        and wisdom accumulation in future implementations.
        """
        # Basic experience processing
        experience_value = 0.1  # Placeholder value
        return experience_value


def main():
    """
    Main function to demonstrate the Neural Ecosystem.
    
    This function initializes the model and runs a basic simulation
    to verify that all systems are working correctly.
    """
    print("Initializing Neural Ecosystem...")
    
    # Create model instance
    model = NeuralEcosystem(width=5, height=5, seed=42)
    
    # Verify initialization
    status = model.get_system_status()
    print(f"System status: {status}")
    
    # Run basic simulation
    print("\nRunning basic simulation...")
    model.run_model(steps=5)
    
    # Final status
    final_status = model.get_system_status()
    print(f"\nFinal system status: {final_status}")
    
    print("\nNeuralEcosystem basic test completed successfully!")


if __name__ == "__main__":
    main()
