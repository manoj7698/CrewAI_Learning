"""
=====================================================================
🚀 PRIVATE EQUITY INTELLIGENCE LABS: MEMORY-STABILIZED COMPANY ENGINE
=====================================================================
SYSTEM PROPERTIES:
  - 100% Offline via local Ollama core infrastructure (Llama 3.1)
  - Unified Memory Pipeline (Short-term Context Caching & Long-term Storage)
  - Embedded text vector transformations via nomic-embed-text
  - Multi-task isolation to completely eliminate instruction parroting
  - Strict Pydantic model coercion forcing requested corporate attributes
=====================================================================
"""

import os
import sys
from typing import List
from pydantic import BaseModel, Field
from crewai import Agent, Task, Crew, Process, LLM, Memory

# =====================================================================
# 0. COMMAND-LINE INTERFACE PARSING (INPUT ENGINE)
# =====================================================================
if len(sys.argv) < 2:
    print("\n❌ RUNTIME ERROR: Missing Target Entity Parameter.")
    print("👉 Usage Syntax: python company_analysis_memory.py \"Company Name\"")
    print("💡 Example:      python company_analysis_memory.py \"Google\"\n")
    sys.exit(1)

TARGET_COMPANY = sys.argv[1]

# =====================================================================
# 1. 🛠️ LOCAL ENVIRONMENT BINDINGS & TELEMETRY BYPASS OVERRIDES
# =====================================================================
# Intercepts background sub-calls and diverts them back to your local Ollama engine
os.environ["OPENAI_API_KEY"] = "local-sandbox-bypass"
os.environ["OPENAI_MODEL_NAME"] = "ollama/llama3.1"
os.environ["OPENAI_BASE_URL"] = "http://localhost:11434/v1"
os.environ["OPENAI_API_BASE"] = "http://localhost:11434/v1"

# Bypasses OpenTelemetry metrics tracing to avoid backend class type conflicts
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["OTEL_SDK_DISABLED"] = "true"

# Defines an explicit local storage home directory for saving memory databases across runs
os.environ["CREWAI_STORAGE_DIR"] = os.path.join(os.getcwd(), ".crewai_cache")

# =====================================================================
# 2. DEFINING PYDANTIC STRUCTURAL OUTPUT COMPLIANCE TARGETS
# =====================================================================
class StockPricePoint(BaseModel):
    month: str = Field(..., description="The sequence timeline milestone marker (e.g., Month 1, Month 2... up to Month 12)")
    projected_price: str = Field(..., description="The estimated projected stock price or forward valuation metric.")

class CorporateDossierSchema(BaseModel):
    summary_overview: str = Field(
        ..., 
        description="A comprehensive, professional narrative overview synthesis detailing what the target company does, its footprint, and corporate strategy."
    )
    visual_projection_of_expected_stock_price_next_12_months: List[StockPricePoint] = Field(
        ..., 
        description="A chronologically sequential array containing exactly 12 individual monthly expected stock price forecasts."
    )
    summary_financials: str = Field(
        ..., 
        description="Vetted baseline summary financials overview detailing scale, standard margins, capital metrics, or revenue baselines."
    )
    key_strengths: List[str] = Field(
        ..., 
        description="Core operational, technological, financial, or market strengths and structural differentiators."
    )
    key_weaknesses: List[str] = Field(
        ..., 
        description="Primary commercial, regulatory, financial, or structural vulnerabilities, weaknesses, or operational bottlenecks."
    )
    key_competitors: List[str] = Field(
        ..., 
        description="The primary direct market competitors, industry peers, and sector positioning alternatives."
    )

# =====================================================================
# 3. CONSTRUCTING EXPERT PERSONAS WITH CUSTOM RATIONALE CONFIGS
# =====================================================================
local_llm = LLM(model="ollama/llama3.1", base_url="http://localhost:11434")

agent_1 = Agent(
    role="Senior Market Analyst",
    goal=f"Extract, isolate, and index raw information about '{TARGET_COMPANY}' from recognized public and private data footprints.",
    backstory="You are an expert market analyst. You focus on data gathering, market tracking, and extracting high-fidelity corporate snapshots.",
    llm=local_llm,
    temperature=0.0, # Complete determinism to ensure accuracy
    verbose=True
)

agent_2 = Agent(
    role="The Devil's Advocate",
    goal="Critique, evaluate, and logically validate all company claims and valuation projections compiled by the crew.",
    backstory="You are a skeptical corporate auditor. You deconstruct causal leaps, strip out marketing buzzwords, and force numerical grounding.",
    llm=local_llm,
    temperature=0.4, # Elevated to support critical reasoning pathways
    verbose=True
)

agent_3 = Agent(
    role="Subsector Domain SME",
    goal="Contextualize company details and generate forward-looking mathematical valuation projections based on sector mechanics.",
    backstory="You hold comprehensive commercial and technical expertise within the specific subsector where the target company operates.",
    llm=local_llm,
    temperature=0.1,
    verbose=True
)

agent_4 = Agent(
    role="Communications Analyst",
    goal="Synthesize raw, context-verified, and audited intelligence metrics into a highly coherent and readable corporate briefing output.",
    backstory="You are an expert investment editor. You turn disparate analytical notes into professional, polished executive materials.",
    llm=local_llm,
    temperature=0.2,
    verbose=True
)

# =====================================================================
# 4. HARDENED INTERLOCKING MULTI-TASK PIPELINE (ANTI-PARROTING)
# =====================================================================

# Task 1: Raw extraction grounded strictly on the dynamic input argument
task_extraction = Task(
    description=(
        f"Perform an exhaustive text-based lookup and extraction profile for the target company: '{TARGET_COMPANY}'. "
        "Locate its foundational operating model, typical summary financials, public strengths, visible market weaknesses, "
        "and primary direct industry competitors. Rely strictly on established, high-authority market milestones."
    ),
    expected_output=f"A complete factual inventory of raw data points mapped out for '{TARGET_COMPANY}'.",
    agent=agent_1
)

# Task 2: Structural 12-Month Projections
task_projection = Task(
    description=(
        f"Review the extracted factual intelligence logs for '{TARGET_COMPANY}'. Apply subsector-specific parameters "
        "and historical sector cycles to build a detailed, month-by-month expected stock price or valuation trajectory "
        "spanning the next 12 months. Define the underlying financial assumptions driving this modeling."
    ),
    expected_output="A vetted domain analysis coupled with a defined 12-month numerical price projection sequence.",
    agent=agent_3
)

# Task 3: Adversarial Validation Rounds
task_audit = Task(
    description=(
        f"Critique and stress-test the company overview, financial metrics, and the 12-month stock projections "
        f"compiled for '{TARGET_COMPANY}'. Expose overly optimistic assumptions, remove vague corporate buzzwords, "
        "and ensure all metrics remain logically sound and cohesive across the board."
    ),
    expected_output="A hardened, pressure-tested corporate record completely stripped of unvetted bias.",
    agent=agent_2
)

# Task 4: Target Structure Generation & Pydantic Coercion
task_final_dossier = Task(
    description=(
        f"Collect the finalized, audited technical and financial intelligence blocks for '{TARGET_COMPANY}'. "
        "Synthesize the findings cleanly into the requested six-part corporate dossier format. "
        "Ensure the stock price projection field outputs exactly 12 individual sequential monthly data objects."
    ),
    expected_output="A definitive corporate intelligence dossier structured into the 6 required output blocks.",
    agent=agent_4,
    output_pydantic=CorporateDossierSchema # Locks down the formatting structure via validation coercion
)

# =====================================================================
# 5. UNIFIED LOCAL MEMORY PIPELINE CONFIGURATION (SHORT & LONG TERM)
# =====================================================================
# Setting up an explicit Memory engine overrides default cloud routing loops
stabilized_memory_engine = Memory(
    llm=local_llm, # Overrides default gpt-4o-mini background calls with your local Llama weights
    embedder={
        "provider": "ollama",
        "config": {
            "model_name": "nomic-embed-text", # Handles vector transformations entirely local
            "url": "http://localhost:11434/api/embeddings"
        }
    }
)

# =====================================================================
# 6. CREW RUNTIME INITIALIZATION & EXECUTION
# =====================================================================
if __name__ == "__main__":
    print("\n====================================================")
    print(f"🛡️ MEMORY-STABILIZED INVESTIGATION WORKSTATION RUNNING")
    print(f"🎯 TARGET CORPORATE ENTITY: {TARGET_COMPANY}")
    print("====================================================\n")

    diligence_crew = Crew(
        agents=[agent_1, agent_2, agent_3, agent_4],
        tasks=[task_extraction, task_projection, task_audit, task_final_dossier],
        process=Process.sequential,        # Enforces a step-by-step linear data flow
        memory=stabilized_memory_engine,   # Registers unified session & persistent storage matrix
        verbose=True
    )

    # Launch the execution loop
    final_output = diligence_crew.kickoff()

    print("\n====================================================")
    print(f"🏆 FINAL COMPREHENSIVE BRIEFING: {TARGET_COMPANY}")
    print("====================================================\n")
    print(final_output)