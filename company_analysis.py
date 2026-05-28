"""
=====================================================================
🚀 PRIVATE EQUITY INTELLIGENCE LABS: COMPREHENSIVE COMPANY DOSSIER ENGINE
=====================================================================
SYSTEM PROPERTIES:
  - 100% Offline via local Ollama core infrastructure (Llama 3.1)
  - Ingestion of target entity name dynamically via Command Line Argument
  - Multi-layered local vector memory enabled with explicit LLM overrides
  - Sequential task isolation to completely eliminate instruction parroting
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
    print("👉 Usage Syntax: python company_analysis.py \"Company Name\"")
    print("💡 Example:      python company_analysis.py \"NVIDIA\"\n")
    sys.exit(1)

TARGET_COMPANY = sys.argv[1]

# =====================================================================
# 1. 🛠️ LOCAL ENVIRONMENT BINDINGS & TELEMETRY BYPASS OVERRIDES
# =====================================================================
# Diverts hidden LiteLLM system sub-calls back to local Ollama instead of OpenAI cloud
os.environ["OPENAI_API_KEY"] = "local-sandbox-bypass"
os.environ["OPENAI_MODEL_NAME"] = "ollama/llama3.1"
os.environ["OPENAI_BASE_URL"] = "http://localhost:11434/v1"
os.environ["OPENAI_API_BASE"] = "http://localhost:11434/v1"

# Suppresses the OpenTelemetry metrics logging bug that crashes Pydantic validators
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["OTEL_SDK_DISABLED"] = "true"

# =====================================================================
# 2. DEFINING PYDANTIC STRUCTURAL OUTPUT COMPLIANCE TARGETS
# =====================================================================
class StockPricePoint(BaseModel):
    month: str = Field(..., description="The timeline marker milestone (e.g., Month 1, Month 2... up to Month 12)")
    projected_price: str = Field(..., description="The estimated, calculated expected stock price or valuation trajectory metric.")

class CorporateDossierSchema(BaseModel):
    summary_overview: str = Field(
        ..., 
        description="A comprehensive, high-impact overview synthesis detailing what the company does, its business model, and footprint."
    )
    visual_projection_of_expected_stock_price_next_12_months: List[StockPricePoint] = Field(
        ..., 
        description="A sequence of exactly 12 individual sequential monthly expected stock price records or valuation indicators."
    )
    summary_financials: str = Field(
        ..., 
        description="Vetted financial baseline performance overview including typical scale metrics, margins, or valuation indicators."
    )
    key_strengths: List[str] = Field(
        ..., 
        description="Core strategic, operational, and structural market differentiators or strengths."
    )
    key_weaknesses: List[str] = Field(
        ..., 
        description="Primary commercial, technological, or structural vulnerabilities, weaknesses, or bottlenecks."
    )
    key_competitors: List[str] = Field(
        ..., 
        description="The primary direct market competitors, peer group alternatives, and competitive landscape positioning elements."
    )

# =====================================================================
# 3. CONSTRUCTING THE EXPERT PERSONAS WITH TARGET TEMPERATURES
# =====================================================================
local_llm = LLM(model="ollama/llama3.1", base_url="http://localhost:11434")

agent_1 = Agent(
    role="Senior Market Analyst",
    goal=f"Extract, isolate, and index raw, high-prestige information about '{TARGET_COMPANY}' from recognized public and private data footprints.",
    backstory="You are an expert sector analyst. You specialize in pulling deep factual profiles and financial benchmarks of target corporations.",
    llm=local_llm,
    temperature=0.0, # Deterministic to prevent hallucinations
    verbose=True
)

agent_2 = Agent(
    role="The Devil's Advocate",
    goal="Critique, challenge, and logically validate the data claims and projections made by other agents.",
    backstory="You are a relentlessly skeptical corporate auditor. You strip out marketing fluff, eliminate corporate buzzwords, and expose unproven causal leaps.",
    llm=local_llm,
    temperature=0.4, # Elevated to allow for rigorous critical phrasing
    verbose=True
)

agent_3 = Agent(
    role="Subsector Domain SME",
    goal="Contextualize entity data and calculate forward-looking financial and valuation projections based on stage-specific sector mechanics.",
    backstory="You hold deep operational expertise within the specific market sector in which the target company operates.",
    llm=local_llm,
    temperature=0.1,
    verbose=True
)

agent_4 = Agent(
    role="Communications Analyst",
    goal="Synthesize raw, context-verified, and audited intelligence data components into a highly coherent and structured corporate briefing output.",
    backstory="You are an expert executive editor. You excel at turning complex corporate data streams into crisp, scannable summaries.",
    llm=local_llm,
    temperature=0.2,
    verbose=True
)

# =====================================================================
# 4. HARDENED INTERLOCKING MULTI-TASK ARCHITECTURE (ANTI-PARROTING)
# =====================================================================

# Task 1: Force deep informational extraction on the CLI input name
task_extraction = Task(
    description=(
        f"Perform an exhaustive information extraction mapping for the target company: '{TARGET_COMPANY}'. "
        "Isolate details concerning its core operational profile, known summary financials, "
        "recognized strengths, visible market weaknesses, and key direct industry competitors. "
        "Rely strictly on high-authority verified corporate and historical market facts."
    ),
    expected_output=f"A highly granular factual inventory of raw intelligence collected for '{TARGET_COMPANY}'.",
    agent=agent_1
)

# Task 2: Sector Contextualization & 12-Month Projections
task_projection = Task(
    description=(
        f"Review the extracted factual intelligence for '{TARGET_COMPANY}'. Apply domain-specific macro trends "
        "and sector parameters to project a detailed, 12-month sequential expected stock price or forward "
        "valuation data matrix. Outline the underlying financial baseline assumptions driving this trajectory."
    ),
    expected_output="A vetted sector analysis coupled with a defined 12-month numerical price projection sequence.",
    agent=agent_3
)

# Task 3: Adversarial Validation Audit
task_audit = Task(
    description=(
        f"Critique and stress-test the company overview, financial data points, and the 12-month stock projections "
        f"compiled for '{TARGET_COMPANY}'. Challenge any optimistic assumptions, flag vague jargon, and verify "
        "that every metric is logically sound and mathematically cohesive."
    ),
    expected_output="A hardened, pressure-tested corporate data log completely stripped of fluff and unvetted bias.",
    agent=agent_2
)

# Task 4: Target Structure Compilation & Schema Coercion
task_final_dossier = Task(
    description=(
        f"Gather the finalized, audited technical and financial intelligence for '{TARGET_COMPANY}'. "
        "Synthesize the findings cleanly into the requested six-part corporate dossier format. "
        "Ensure all array blocks (takeaways, weaknesses, competitors) are rendered as crisp, individual bullet strings."
    ),
    expected_output="A definitive corporate intelligence dossier structured into the 6 required output blocks.",
    agent=agent_4,
    output_pydantic=CorporateDossierSchema # Enforces structural validation and shields against layout drift
)

# =====================================================================
# 5. LOCAL COGNITIVE MEMORY HOOK (USES CORRECTED OLLAMA CONFIG DICT)
# =====================================================================
diligence_memory = Memory(
    llm=local_llm, # Overrides background gpt-4o-mini calls with your local Llama instance
    embedder={
        "provider": "ollama",
        "config": {
            "model_name": "nomic-embed-text",
            "url": "http://localhost:11434/api/embeddings"
        }
    }
)

# =====================================================================
# 6. CREW RUNTIME INITIALIZATION & EXECUTION
# =====================================================================
if __name__ == "__main__":
    print("\n====================================================")
    print(f"🛡️ OFF-LINE COMPANY INVESTIGATION WORKSTATION INITIATED")
    print(f"🎯 TARGET CORPORATE ENTITY: {TARGET_COMPANY}")
    print("====================================================\n")

    diligence_crew = Crew(
        agents=[agent_1, agent_2, agent_3, agent_4],
        tasks=[task_extraction, task_projection, task_audit, task_final_dossier],
        process=Process.sequential, # Guarantees linear data flow to prevent parroting
        memory=diligence_memory,    # Offline local memory cache active
        verbose=True
    )

    # Launch execution
    final_output = diligence_crew.kickoff()

    print("\n====================================================")
    print(f"🏆 FINAL POSITIONING BRIEF: {TARGET_COMPANY}")
    print("====================================================\n")
    print(final_output)