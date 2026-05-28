"""
=====================================================================
🚀 PRIVATE EQUITY INTELLIGENCE LABS: HIERARCHICAL MULTI-TURN REVIEW ENGINE
=====================================================================
SYSTEM PROPERTIES:
  - 100% Offline via local Ollama core infrastructure (Llama 3.1)
  - Hierarchical Manager Architecture managing dynamic team execution
  - Multi-stage validation loop enabling iterative Devil's Advocate audits
  - Embedded text vector transformations via nomic-embed-text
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
    print("👉 Usage Syntax: python company_analysis_hierarchical.py \"Company Name\"")
    print("💡 Example:      python company_analysis_hierarchical.py \"AMD\"\n")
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
# 3. CONSTRUCTING EXPERT PERSONAS AND THE CENTRAL SUPERVISOR
# =====================================================================
local_llm = LLM(model="ollama/llama3.1", base_url="http://localhost:11434")

# THE ARCHITECTURAL CORE: Custom Manager Agent to coordinate the workflow loop
manager_agent = Agent(
    role="Executive Project Manager",
    goal="Supervise the corporate research team, coordinate dynamic task delegation, and explicitly use the Devil's Advocate agent multiple times to iteratively audit and optimize all final outputs.",
    backstory=(
        "You are a meticulous, quality-obsessed Managing Director at a premier private equity fund. "
        "You orchestrate specialized analytical workflows. Your hallmark operating methodology is "
        "deep iterative reflection: you refuse to finalize any corporate dossier until it has been run "
        "through multiple separate cycles of aggressive, adversarial critique by the Devil's Advocate "
        "to completely eliminate optimism, jargon, and logical leaps."
    ),
    llm=local_llm,
    temperature=0.1,
    allow_delegation=True, # Required: Authorizes the supervisor to hand off assignments
    verbose=True
)

# Downstream Worker Agents (Delegation is locked to False to preserve managerial control)
agent_1 = Agent(
    role="Senior Market Analyst",
    goal=f"Extract, isolate, and index raw information about '{TARGET_COMPANY}' from recognized public and private data footprints.",
    backstory="You are an expert market analyst. You focus on data gathering, market tracking, and extracting high-fidelity corporate snapshots.",
    llm=local_llm,
    temperature=0.0, 
    allow_delegation=False,
    verbose=True
)

agent_2 = Agent(
    role="The Devil's Advocate",
    goal="Critique, evaluate, and logically validate all company claims and valuation projections compiled by the crew.",
    backstory="You are a skeptical corporate auditor. You deconstruct causal leaps, strip out marketing buzzwords, and force numerical grounding.",
    llm=local_llm,
    temperature=0.4, 
    allow_delegation=False,
    verbose=True
)

agent_3 = Agent(
    role="Subsector Domain SME",
    goal="Contextualize company details and generate forward-looking mathematical valuation projections based on sector mechanics.",
    backstory="You hold comprehensive commercial and technical expertise within the specific subsector where the target company operates.",
    llm=local_llm,
    temperature=0.1,
    allow_delegation=False,
    verbose=True
)

agent_4 = Agent(
    role="Communications Analyst",
    goal="Synthesize raw, context-verified, and audited intelligence metrics into a highly coherent and readable corporate briefing output.",
    backstory="You are an expert investment editor. You turn disparate analytical notes into professional, polished executive materials.",
    llm=local_llm,
    temperature=0.2,
    allow_delegation=False,
    verbose=True
)

# =====================================================================
# 4. HARDENED CHECKPOINT TASKS (FORCED ITERATION ENGINE)
# Note: In Hierarchical design, we omit fixed 'agent=' keys so the Manager delegates dynamically
# =====================================================================

# Gate 1: Baseline Ingestion
task_extraction = Task(
    description=(
        f"Perform an exhaustive lookup and extraction profile for the target company: '{TARGET_COMPANY}'. "
        "Locate its foundational operating model, typical summary financials, public strengths, visible market weaknesses, "
        "and primary direct industry competitors. Delegate this to the best data-gathering specialist."
    ),
    expected_output=f"A complete factual inventory of raw data points mapped out for '{TARGET_COMPANY}'."
)

# Gate 2: Technical Modeling
task_projection = Task(
    description=(
        f"Review the extracted factual intelligence logs for '{TARGET_COMPANY}'. Apply subsector-specific parameters "
        "and historical sector cycles to build a detailed, month-by-month expected stock price or valuation trajectory "
        "spanning the next 12 months. Outline the underlying financial assumptions driving this modeling."
    ),
    expected_output="A vetted domain analysis coupled with a defined 12-month numerical price projection sequence."
)

# Gate 3: FIRST ADVERSARIAL AUDIT LOOP (Forced routing to Devil's Advocate)
task_initial_audit = Task(
    description=(
        f"Perform the FIRST comprehensive stress-test and logic validation of the company overview, financials, "
        f"and stock price projections generated for '{TARGET_COMPANY}'. Delegate this explicitly to your Devil's Advocate "
        "to identify unproven assumptions, gaps in logic, or overly optimistic metrics. Send the criticisms back to the team."
    ),
    expected_output="A rigid diagnostic log mapping out vulnerabilities, missing baselines, and text gaps."
)

# Gate 4: SECOND ADVERSARIAL AUDIT LOOP (Forced iterative hardening)
task_secondary_hardening = Task(
    description=(
        f"Conduct a SECOND, deep adversarial audit cycle on the updated intelligence data compiled for '{TARGET_COMPANY}'. "
        "Ensure all previously flagged gaps have been completely fixed, vague corporate jargon is completely removed, "
        "and every forward-looking metric is logically sound, defensive, and realistic."
    ),
    expected_output="A completely hardened, twice-audited corporate record stripped of unvetted bias and fluff."
)

# Gate 5: Structure Compilation & Pydantic Coercion
task_final_dossier = Task(
    description=(
        f"Collect the finalized, twice-audited technical and financial intelligence blocks for '{TARGET_COMPANY}'. "
        "Synthesize the findings cleanly into the requested six-part corporate dossier format. "
        "Ensure the stock price projection field outputs exactly 12 individual sequential monthly data objects."
    ),
    expected_output="A definitive corporate intelligence dossier structured into the 6 required output blocks.",
    output_pydantic=CorporateDossierSchema # Locks formatting via validation coercion
)

# =====================================================================
# 5. UNIFIED LOCAL MEMORY PIPELINE CONFIGURATION
# =====================================================================
stabilized_memory_engine = Memory(
    llm=local_llm,
    embedder={
        "provider": "ollama",
        "config": {
            "model_name": "nomic-embed-text",
            "url": "http://localhost:11434/api/embeddings"
        }
    }
)

# =====================================================================
# 6. CREW RUNTIME INITIALIZATION WITH CUSTOM MANAGER
# =====================================================================
if __name__ == "__main__":
    print("\n====================================================")
    print(f"🛡️ HIERARCHICAL INVESTIGATION WORKSTATION INITIATED")
    print(f"🎮 CENTRAL SUPERVISOR: Executive Project Manager")
    print(f"🎯 TARGET CORPORATE ENTITY: {TARGET_COMPANY}")
    print("====================================================\n")

    hierarchical_crew = Crew(
        agents=[agent_1, agent_2, agent_3, agent_4], # Available worker pool
        tasks=[task_extraction, task_projection, task_initial_audit, task_secondary_hardening, task_final_dossier],
        
        # HIERARCHICAL LAYER INTERLOCKS:
        process=Process.hierarchical,
        manager_agent=manager_agent,  # Sets your custom quality-obsessed manager agent
        
        memory=stabilized_memory_engine,
        verbose=True
    )

    # Launch execution
    final_output = hierarchical_crew.kickoff()

    print("\n====================================================")
    print(f"🏆 FINAL VERIFIED DOSSIER BRIEFING: {TARGET_COMPANY}")
    print("====================================================\n")
    print(final_output)