from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class LatestAiDevelopmentCrew():
    
    """LatestAiDevelopment crew"""

    agents_config: "config/agents.yaml"
    tasks_config:  "config/tasks.yaml"

    @agent
    def researcher(self) -> Agent:
        return Agent(
        config=self.agents_config['researcher'], # type: ignore[index]
        # verbose=True,
        tools=[SerperDevTool()],
        cache = True,
        )

    @agent
    def reporting_analyst(self) -> Agent:
        return Agent(
        config=self.agents_config['reporting_analyst'], # type: ignore[index]
        # verbose=True,
        cache = True,
        )

    @task
    def research_task(self) -> Task:
        return Task(
        config=self.tasks_config['research_task'], # type: ignore[index]
        agent = self.researcher(), # Assign the researcher agent to this task
        )

    @task
    def reporting_task(self) -> Task:
        return Task(
        config=self.tasks_config['reporting_task'], # type: ignore[index]
        output_file='output/report.md', # This is the file that will be contain the final report.
        agent = self.reporting_analyst(), # Assign the reporting_analyst agent to this task
        )

    @crew
    def crew(self) -> Crew:
        """Creates the LatestAiDevelopment crew"""
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
        
if __name__ == "__main__":
    devcrew = LatestAiDevelopmentCrew()
    devcrew.crew().kickoff(
        inputs={
            "topic": "Importance of Competitive Programming for Software Engineers in 2025",
        }
    )