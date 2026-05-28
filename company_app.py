"""
=====================================================================
🚀 PRIVATE EQUITY INTELLIGENCE LABS: STREAMLIT HIERARCHICAL WORKSTATION
=====================================================================
SYSTEM PROPERTIES:
  - 100% Offline via local Ollama core infrastructure (Llama 3.1)
  - Browser UI Form with Hierarchical Supervisor Orchestration Engine
  - Dynamic Multi-Turn Review Loops utilizing the Devil's Advocate Agent
  - Unified Memory Pipeline (Short-term Context & Long-term Cache)
  - Hardened Local Tool-Calling Guardrails to prevent validation type crashes
=====================================================================
"""

import os
from typing import List
import streamlit as st
from pydantic import BaseModel, Field
from crewai import Agent, Task, Crew, Process, LLM, Memory

# =====================================================================
# 1. 🛠️ LOCAL ENVIRONMENT BINDINGS & TELEMETRY BYPASS OVERRIDES
# =====================================================================
os.environ["OPENAI_API_KEY"] = "local-sandbox-bypass"
os.environ["OPENAI_MODEL_NAME"] = "ollama/llama3.1"
os.environ["OPENAI_BASE_URL"] = "http://localhost:11434/v1"
os.environ["OPENAI_API_BASE"] = "http://localhost:11434/v1"
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ["CREWAI_STORAGE_DIR"] = os.path.join(os.getcwd(), ".crewai_cache")

# =====================================================================
# 2. UNIVERSAL LOCAL TOOL-CALLING SYNTAX GUARDRAIL
# =====================================================================
# This string prevents the local model from generating malformed list syntax 
# when invoking internal background search tools.
TOOL_GUARDRAIL = (
    "\n\n[CRITICAL SYSTEM RULE]: When calling any function or tool that requires "
    "a list or array input parameter (such as the internal framework 'search_memory' tool), "
    "you MUST format the arguments as a clean JSON array of strings wrapped in double "
    "quotes, exactly like this: [\"query 1\", \"query 2\"]. "
    "Never wrap the entire array inside an outer string block, and never use single quotes "
    "inside tool parameter fields. Failure to output raw JSON arrays will crash the framework."
)

# =====================================================================
# 3. DEFINING PYDANTIC STRUCTURAL OUTPUT COMPLIANCE TARGETS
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
# 4. STREAMLIT FRONTEND WEB-INTERFACE LAYOUT
# =====================================================================
st.set_page_config(page_title="Hierarchical Intelligence Lab", layout="wide")

st.title("💼 Enterprise Corporate Intelligence Workstation")
st.caption("⚡ Powered by 100% Local Hierarchical Supervisor Architecture (Ollama / Llama 3.1)")

# Create an isolated browser user entry form
with st.form("investigation_form"):
    st.write("### 🔍 Hierarchical Target Investigation Setup")
    target_company = st.text_input(
        "Enter Corporate Entity Name Verbatim", 
        placeholder="e.g., AMD, Intel, Tesla, Microsoft, Roper..."
    )
    
    # Execution Trigger Button
    submit_button = st.form_submit_button(label="🚀 Launch Multi-Turn Supervised Audit Pipeline")

# =====================================================================
# 5. EXECUTION FLOW HOOK ON USER INTERACTION
# =====================================================================
if submit_button:
    if not target_company.strip():
        st.error("❌ Action Blocked: Please enter a valid corporate entity name before starting execution.")
    else:
        # Spin up visual browser waiting state indicator box
        with st.spinner(f"Orchestrating Hierarchical Workstream for '{target_company}'... Running multi-stage extraction, domain modeling, and iterative Devil's Advocate audit cycles. (Check terminal for granular logs)"):
            try:
                # ─── INSTANTIATE EXPERT PERSONAS AND CENTRAL SUPERVISOR ─────
                local_llm = LLM(model="ollama/llama3.1", base_url="http://localhost:11434")

                # THE ARCHITECTURAL CORE: Supervisor to manage task execution loops
                manager_agent = Agent(
                    role="Executive Project Manager",
                    goal="Supervise the corporate research team, coordinate task delegation, and explicitly use the Devil's Advocate agent multiple times to iteratively audit and optimize all outputs.",
                    backstory=(
                        "You are a meticulous, quality-obsessed Managing Director at a premier private equity fund. "
                        "You orchestrate analytical workflows. Your hallmark operating methodology is "
                        "deep iterative reflection: you refuse to finalize any corporate dossier until it has been run "
                        "through multiple separate cycles of aggressive, adversarial critique by the Devil's Advocate "
                        "to completely eliminate optimism, jargon, and logical leaps." + TOOL_GUARDRAIL
                    ),
                    llm=local_llm,
                    temperature=0.1,
                    allow_delegation=True, # Authorizes supervisor to allocate tasks and request revisions
                    verbose=True
                )

                # Downstream Worker Agents (Delegation locked to False to preserve managerial control)
                agent_1 = Agent(
                    role="Senior Market Analyst",
                    goal=f"Extract, isolate, and index raw information about '{target_company}' from recognized public and private data footprints.",
                    backstory="You are an expert market analyst specializing in data gathering and high-fidelity corporate snapshots." + TOOL_GUARDRAIL,
                    llm=local_llm,
                    temperature=0.0,
                    allow_delegation=False,
                    verbose=True
                )

                agent_2 = Agent(
                    role="The Devil's Advocate",
                    goal="Critique, evaluate, and logically validate all company claims and valuation projections compiled by the crew.",
                    backstory="You are a skeptical corporate auditor. You deconstruct causal leaps, strip out marketing buzzwords, and force numerical grounding." + TOOL_GUARDRAIL,
                    llm=local_llm,
                    temperature=0.4,
                    allow_delegation=False,
                    verbose=True
                )

                agent_3 = Agent(
                    role="Subsector Domain SME",
                    goal="Contextualize company details and generate forward-looking mathematical valuation projections based on sector mechanics.",
                    backstory="You hold comprehensive commercial and technical expertise within the specific subsector where the target company operates." + TOOL_GUARDRAIL,
                    llm=local_llm,
                    temperature=0.1,
                    allow_delegation=False,
                    verbose=True
                )

                agent_4 = Agent(
                    role="Communications Analyst",
                    goal="Synthesize raw, context-verified, and audited intelligence metrics into a highly coherent and readable corporate briefing output.",
                    backstory="You are an expert investment editor. You turn disparate analytical notes into professional, polished executive materials." + TOOL_GUARDRAIL,
                    llm=local_llm,
                    temperature=0.2,
                    allow_delegation=False,
                    verbose=True
                )

                # ─── LINK CHECKPOINT TASKS (DYNAMIC DELEGATION MANIFEST) ─────
                # Notice: In true Hierarchical designs, we omit hardcoded 'agent=' keys 
                # so the manager can route, review, and loop tasks autonomously.
                task_extraction = Task(
                    description=(
                        f"Perform an exhaustive text-based lookup and extraction profile for the target company: '{target_company}'. "
                        "Locate its foundational operating model, typical summary financials, public strengths, visible market weaknesses, "
                        "and primary direct industry competitors. Route this to the best data-gathering specialist."
                    ),
                    expected_output=f"A complete factual inventory of raw data points mapped out for '{target_company}'."
                )

                task_projection = Task(
                    description=(
                        f"Review the extracted factual intelligence logs for '{target_company}'. Apply subsector-specific parameters "
                        "and historical sector cycles to build a detailed, month-by-month expected stock price or valuation trajectory "
                        "spanning the next 12 months. Outline the underlying financial assumptions driving this modeling."
                    ),
                    expected_output="A vetted domain analysis coupled with a defined 12-month numerical price projection sequence."
                )

                # GATE 3: FIRST ADVERSARIAL AUDIT LOOP (Forced routing to Devil's Advocate)
                task_initial_audit = Task(
                    description=(
                        f"Perform the FIRST comprehensive stress-test and logic validation of the company overview, financials, "
                        f"and stock price projections generated for '{target_company}'. Delegate this explicitly to your Devil's Advocate "
                        "to identify unproven assumptions, gaps in logic, or overly optimistic metrics. Send the criticisms back to the team."
                    ),
                    expected_output="A rigid diagnostic log mapping out vulnerabilities, missing baselines, and text gaps."
                )

                # GATE 4: SECOND ADVERSARIAL AUDIT LOOP (Forced iterative hardening)
                task_secondary_hardening = Task(
                    description=(
                        f"Conduct a SECOND, deep adversarial audit cycle on the updated intelligence data compiled for '{target_company}'. "
                        "Ensure all previously flagged gaps have been completely fixed, vague corporate jargon is completely removed, "
                        "and every forward-looking metric is logically sound, defensive, and realistic."
                    ),
                    expected_output="A completely hardened, twice-audited corporate record stripped of unvetted bias and fluff."
                )

                task_final_dossier = Task(
                    description=(
                        f"Collect the finalized, twice-audited technical and financial intelligence blocks for '{target_company}'. "
                        "Synthesize the findings cleanly into the requested six-part corporate dossier format. "
                        "Ensure the stock price projection field outputs exactly 12 individual sequential monthly data objects."
                    ),
                    expected_output="A definitive corporate intelligence dossier structured into the 6 required output blocks.",
                    output_pydantic=CorporateDossierSchema
                )

                # ─── TRIGGER STABILIZED VECTOR CACHE ───────────────────────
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

                # ─── ASSEMBLE AND KICKOFF THE PIPELINE ───────────────────────
                hierarchical_crew = Crew(
                    agents=[agent_1, agent_2, agent_3, agent_4],
                    tasks=[task_extraction, task_projection, task_initial_audit, task_secondary_hardening, task_final_dossier],
                    
                    # HIERARCHICAL MANAGER SWITCH INTERLOCKS:
                    process=Process.hierarchical,
                    manager_agent=manager_agent,  # Sets your quality-obsessed manager agent as controller
                    
                    memory=stabilized_memory_engine,
                    verbose=True
                )

                # Execute backend workflow
                crew_output = hierarchical_crew.kickoff()
                
                # Extract the native parsed Pydantic data container object
                dossier_data: CorporateDossierSchema = crew_output.pydantic
                
                st.success(f"📊 Completed Investment Profile Analysis for {target_company}!")

                # ─── RENDER METRIC REPORT PANELS TO THE WEB VIEW ───────────────
                st.markdown("---")
                
                tab1, tab2, tab3 = st.tabs(["📝 Overview & Financials", "📈 12-Month Valuation Projection", "⚔️ Strategic SWOT Positioning"])
                
                with tab1:
                    st.subheader("1. Summary Overview")
                    st.info(dossier_data.summary_overview)
                    
                    st.subheader("3. Summary Financials")
                    st.code(dossier_data.summary_financials, language="text")
                    
                with tab2:
                    st.subheader("2. Expected Monthly Stock Valuation Vectors")
                    price_records = [
                        {"Month Timeline": pt.month, "Projected Stock Value Indicator": pt.projected_price}
                        for pt in dossier_data.visual_projection_of_expected_stock_price_next_12_months
                    ]
                    st.dataframe(price_records, use_container_width=True)
                    
                with tab3:
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("### 🟢 Core Corporate Strengths")
                        for strength in dossier_data.key_strengths:
                            st.markdown(f"- **{strength}**")
                            
                        st.markdown("### ⚔️ Primary Direct Industry Competitors")
                        for competitor in dossier_data.key_competitors:
                            st.markdown(f"- `{competitor}`")
                            
                    with col2:
                        st.markdown("### 🔴 Critical Vulnerabilities & Weaknesses")
                        for weakness in dossier_data.key_weaknesses:
                            st.markdown(f"- *{weakness}*")

            except Exception as e:
                st.error(f"⚠️ Structural Pipeline Exception Encountered: {str(e)}")