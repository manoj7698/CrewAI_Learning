"""
=====================================================================
🚀 PRIVATE EQUITY INTELLIGENCE LABS: ADVANCED 4-AGENT HIERARCHICAL CREW
=====================================================================
SYSTEM PROPERTIES: 
  - 100% Offline via local Ollama core infrastructure
  - Multi-layered vector database-driven short term memory enabled
  - Managed Hierarchical Control Loop via dynamic Manager routing
  - Strict Pydantic output schema coercion targeting requested formats
=====================================================================
"""

import os
import zipfile
import xml.etree.ElementTree as ET
from typing import List
from pydantic import BaseModel, Field
from crewai import Agent, Task, Crew, Process, LLM, Memory
from crewai.tools import tool

# =====================================================================
# 🛠️ LOCAL ENVIRONMENT BINDINGS: OVERRIDE HIDDEN OPENAI DEFAULTS
# =====================================================================
# These lines force CrewAI's background memory analyzers to talk to Ollama
os.environ["OPENAI_API_KEY"] = "local-sandbox-bypass"
os.environ["OPENAI_MODEL_NAME"] = "ollama/llama3.1"

# Set both base URL definitions to capture both old and new SDK layers
os.environ["OPENAI_BASE_URL"] = "http://localhost:11434/v1"
os.environ["OPENAI_API_BASE"] = "http://localhost:11434/v1"

# 🚫 TELEMETRY BYPASS: Suppress the open OpenTelemetry metric validation bug
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["OTEL_SDK_DISABLED"] = "true"

# =====================================================================
# 0. DEFINE USER CONTROL VARIABLES (SANDBOX SETTINGS)
# =====================================================================
LIMIT_ONLY_TO_UPLOADED_SOURCES = "YES"
TARGET_FILE = "Storyline June Session.docx"

# =====================================================================
# 1. CORE CUSTOM TOOL: NATIVE DRY-COMPILATION DOCX EXTRACTOR
# =====================================================================
@tool("Diligence Workspace Ingestion Tool")
def parse_local_diligence_docx(file_name: str) -> str:
    """
    Ingests and extracts raw textual data lines from an enterprise Word Document (.docx)
    saved within the workspace directory. Use this tool automatically to pull text 
    evidence required for technical evaluation.
    """
    clean_name = file_name.strip("'\"")
    if LIMIT_ONLY_TO_UPLOADED_SOURCES == "YES" and clean_name != TARGET_FILE:
        return f"CRITICAL BOUNDARY ERROR: Source isolation is active. You are forbidden from reading '{clean_name}'. Only '{TARGET_FILE}' is accessible."

    if not os.path.exists(clean_name):
        return f"CRITICAL FILE ERROR: Document '{clean_name}' not detected in path. Available: {os.listdir('.')}"

    try:
        # Native extraction of OpenXML strings inside a docx wrapper
        with zipfile.ZipFile(clean_name) as docx:
            tree = ET.fromstring(docx.read('word/document.xml'))
            paragraphs = []
            for para in tree.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
                text = ''.join(node.text for node in para.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t') if node.text)
                if text.strip():
                    paragraphs.append(text)
            
            if not paragraphs:
                return "WARNING: Target OpenXML structure successfully mapped but returned zero usable text lines."
            return "\n".join(paragraphs)
            
    except Exception as e:
        return f"SYSTEM EXCEPTION: Failed to process document file streams due to extraction error: {str(e)}"

# =====================================================================
# 2. DEFINING PYDANTIC STRUCTURAL OUTPUT COMPLIANCE TARGETS
# =====================================================================
class ExecutiveDossierSchema(BaseModel):
    summary: str = Field(
        ..., 
        description="Comprehensive professional narrative synthesis of technical findings mapping directly to underwriting implications."
    )
    key_takeaways_in_bullet_points: List[str] = Field(
        ..., 
        description="Granular, stage-adjusted operational exposures, milestones, or technical risk findings."
    )
    key_assumptions_in_bullet_points: List[str] = Field(
        ..., 
        description="Explicit baseline metrics, data dependencies, or source document boundary constraints assumed."
    )
    tldr: str = Field(
        ..., 
        description="A single-sentence absolute distillation of the executive essence and decision relevance of the text."
    )

# =====================================================================
# 3. CONSTRUCTING EXPERT PERSONAS WITH OPTIMIZED TEMPERATURES
# =====================================================================
local_llm = LLM(model="ollama/llama3.1", base_url="http://localhost:11434")

agent_1 = Agent(
    role="Senior Market Research Analyst",
    goal="Extract and identify core technical, operational, or strategic gaps, risks, and functional constraints inherent to the source material.",
    backstory="You are hyper-deterministic, literal, completely objective, and focused exclusively on raw data metrics.",
    llm=local_llm,
    temperature=0.0,
    tools=[parse_local_diligence_docx],
    verbose=True
)

agent_2 = Agent(
    role="Subsector Domain SME",
    goal="Inject contextual verification and adjust data metrics against stage-specific operational benchmarks.",
    backstory="You throw out generic maturity templates. You adjust engineering assessments based on the target entity's scale and operational reality.",
    llm=local_llm,
    temperature=0.2,
    verbose=True
)

agent_3 = Agent(
    role="Executive Communications Director",
    goal="Synthesize technical and operational constraints into highly formatted, compact executive deliverables.",
    backstory="You are a master of business optimization. You ensure corporate briefs follow crisp structures without narrative drift.",
    llm=local_llm,
    temperature=0.3,
    verbose=True
)

agent_4 = Agent(
    role="The Devil's Advocate",
    goal="Deconstruct crew findings to look for unproven causal leaps, buzzwords, or ungrounded claims.",
    backstory="You are a skeptical, contrarian auditor. You pressure-test arguments and force the crew to maximize technical precision.",
    llm=local_llm,
    temperature=0.5,
    verbose=True
)

# =====================================================================
# 4. TASK LOGIC PACKAGING WITH TARGET COERCION
# =====================================================================
diligence_analysis_task = Task(
    description=(
        f"Step 1: Use the Diligence Workspace Ingestion Tool to process '{TARGET_FILE}'.\n"
        f"Step 2: Have the analyst extract the underlying core findings.\n"
        f"Step 3: Have the SME verify findings against technical benchmarking expectations.\n"
        f"Step 4: Have the Devil's Advocate audit the logic through an internal critique round to fix buzzwords.\n"
        f"Step 5: Synthesize everything into the strict 4-part target layout model structure."
    ),
    expected_output="An uncompromised corporate intelligence deliverable containing exactly: a Summary, Key Takeaways, Key Assumptions, and a single-sentence TLDR.",
    agent=agent_3, # Executive Communications Director owns the structural finish line
    output_pydantic=ExecutiveDossierSchema # Locks the output structure to our Pydantic layout model
)

# =====================================================================
# 5. LOCAL COGNITIVE MEMORY HOOK (OVERBOARDS GPT-4O-MINI DEFAULT)
# =====================================================================
diligence_memory = Memory(
    llm=local_llm, # 🧠 CRITICAL: Overrides gpt-4o-mini with your local Llama engine!
    embedder={
        "provider": "ollama",
        "config": {
            "model_name": "nomic-embed-text",
            "url": "http://localhost:11434/api/embeddings"
        }
    }
)

# =====================================================================
# 6. HIERARCHICAL CREW INITIALIZATION (THE ORCHESTRATION LAYER)
# =====================================================================
if __name__ == "__main__":
    print("====================================================")
    print("🛡️ RUNNING PRODUCTION-GRADE OFF-LINE WORKFLOW CREW")
    print("====================================================\n")

    diligence_crew = Crew(
        agents=[agent_1, agent_2, agent_3, agent_4],
        tasks=[diligence_analysis_task],
        process=Process.hierarchical,
        manager_llm=local_llm, 
        memory=diligence_memory, # Pass the custom configured local memory engine
        verbose=True
    )

    # Trigger execution
    final_output = diligence_crew.kickoff()

    print("\n====================================================")
    print("🏆 FINAL PRESSURE-TESTED SYSTEM RESULT")
    print("====================================================\n")
    print(final_output)