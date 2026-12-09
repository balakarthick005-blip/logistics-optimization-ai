import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task






@CrewBase
class LogisticsOptimizationAutomationCrew:
    """LogisticsOptimizationAutomation crew"""

    
    @agent
    def logistics_analyst(self) -> Agent:
        
        return Agent(
            config=self.agents_config["logistics_analyst"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def optimization_strategist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["optimization_strategist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    

    
    @task
    def analyze_logistics_operations(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_logistics_operations"],
            markdown=False,
            
            
        )
    
    @task
    def develop_optimization_strategies(self) -> Task:
        return Task(
            config=self.tasks_config["develop_optimization_strategies"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the LogisticsOptimizationAutomation crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


