import sys
print("=== WEEK 3 INSTALLED ENVIRONMENT SMOKE TEST ===")

try:
    import crewai
    print(f"✅ CrewAI Engine: Active (v{crewai.__version__})")
except ImportError:
    print("❌ Failure: CrewAI Core framework not found in this environment.")

try:
    import chromadb
    print("✅ Chroma Vector Engine: Compiled and Active")
except ImportError:
    print("❌ Failure: Local Vector database libraries missing.")

try:
    from langchain_ollama import ChatOllama
    print("✅ Local Ollama Module Bridge: Verified")
except ImportError:
    print("✅ Note: Using native CrewAI LLM structures.")

print("\nPython Environment Runtime Path:")
print(sys.executable)
print("================================================")