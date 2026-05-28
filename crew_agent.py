"""
=====================================================================
🚀 WORKSPACE METADATA: WEEK 2 MULTI-AGENT CREWPLAYGROUND
=====================================================================
PURPOSE: Demonstrates multi-agent orchestration using CrewAI connected 
         to a completely offline local Ollama 'llama3.1' engine.
=====================================================================
"""

from crewai import Agent, Task, Crew, Process, LLM

# =====================================================================
# 1. CONNECT TO YOUR ACTIVE LOCAL OLLAMA INSTANCE
# =====================================================================
# CrewAI wraps this string and sends it straight to your background port
local_llm = LLM(
    model="ollama/llama3.1",
    base_url="http://localhost:11434",
    temperature=0.2
)

# =====================================================================
# 2. DEFINE THE ROLES AND BACKSTORIES (THE AGENTS)
# =====================================================================

# Agent 1: The analytical researcher
researcher = Agent(
    role="Senior Market Research Analyst",
    goal="Uncover emerging technology adoption metrics and growth bottlenecks.",
    backstory=(
        "You excel at reading vague industry trends and stripping away corporate fluff. "
        "You focus heavily on concrete data, operational metrics, and structural risks."
    ),
    verbose=True,
    llm=local_llm # Traps this specific agent's brain inside your local llama3.1
)

# Agent 2: The executive communications expert
writer = Agent(
    role="Executive Communications Director",
    goal="Translate raw industry metrics into high-level executive summaries.",
    backstory=(
        "You are an expert at taking dense analytical spreadsheets and turning them "
        "into sharp, punchy briefings designed for investment committees and senior leadership."
    ),
    verbose=True,
    llm=local_llm
)

# =====================================================================
# 3. DEFINE THE PIPELINE WORKFLOW (THE TASKS)
# =====================================================================

task_research = Task(
    description=(
        "Analyze the current market landscape for enterprise AI automation frameworks. "
        "Identify the top 2 growth bottlenecks scaling companies face when deploying local LLMs."
    ),
    expected_output="A bulleted list outlining 2 specific operational risks or technical bottlenecks.",
    agent=researcher
)

task_report = Task(
    description=(
        "Review the bulleted bottleneck notes provided by the research analyst. "
        "Synthesize them into a professional 2-paragraph executive brief for an investment board."
    ),
    expected_output="A highly professional 2-paragraph executive text summary.",
    agent=writer
)

# =====================================================================
# 4. LAUNCH THE COLLABORATIVE EXECUTION LOOP
# =====================================================================
if __name__ == "__main__":
    print("====================================================")
    print("🚀 CrewAI Multi-Agent Assembly Initialized...")
    print("====================================================\n")

    # Assemble the crew and force a sequential task handoff process
    tech_crew = Crew(
        agents=[researcher, writer],
        tasks=[task_research, task_report],
        process=Process.sequential
    )

    # Fire off the pipeline!
    result = tech_crew.kickoff()

    print("\n====================================================")
    print("👑 FINAL EXECUTIVE COMMITTEE REPORT DELIVERY:")
    print("====================================================\n")
    print(result)