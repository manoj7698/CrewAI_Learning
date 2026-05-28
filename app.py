import os
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage

# =====================================================================
# 1. INITIALIZE LOCAL LLM
# =====================================================================
# This targets the native port Ollama exposes on your laptop.
# We set temperature to 0.0 to enforce strict, predictable tool selection.
llm = ChatOllama(
    model="llama3.1",
    temperature=0.0,
    base_url="http://localhost:11434"
)

# =====================================================================
# 2. DEFINE NATIVE PYTHON TOOLS
# =====================================================================
# Docstrings are CRITICAL here. The LLM reads the function description 
# and arguments to determine if it should invoke the tool.

@tool
def check_local_weather(city: str) -> str:
    """Checks the current live weather metrics for a specified city name."""
    # Mocking a fast API behavior locally
    city_clean = city.strip().lower()
    if "frisco" in city_clean:
        return "Frisco, TX: Clear sky, 78°F (25°C). Humidity 45%."
    return f"{city.title()}: Partly cloudy, 68°F (20°C)."

@tool
def read_system_status_file() -> str:
    """Reads the localized system status log file from the local disk path."""
    log_path = "system_status.txt"
    if not os.path.exists(log_path):
        return "Error: File 'system_status.txt' not found on disk. Create it first."
    
    with open(log_path, "r") as f:
        return f.read()

# Package tools into an accessible list and bind them to our model interface
tools_list = [check_local_weather, read_system_status_file]
llm_with_tools = llm.bind_tools(tools_list)

# =====================================================================
# 3. EXECUTING THE MANUALLY ORCHESTRATED REACTION LOOP
# =====================================================================
def run_agent(user_prompt: str):
    print(f"\n[User]: {user_prompt}")
    
    # Pack initial payload into LangChain message arrays
    messages = [HumanMessage(content=user_prompt)]
    
    # Phase A: Pass state to model and request reasoning / tool calculation
    ai_response = llm_with_tools.invoke(messages)
    messages.append(ai_response)
    
    # Phase B: Verify if the model requested an external tool call
    if ai_response.tool_calls:
        for tool_call in ai_response.tool_calls:
            print(f"🤖 [Agent]: Decided to execute tool -> '{tool_call['name']}' with arguments: {tool_call['args']}")
            
            # Match string name back to the physical Python executable block
            selected_tool = next(t for t in tools_list if t.name == tool_call["name"])
            tool_output = selected_tool.invoke(tool_call["args"])
            print(f"⚙️ [System Tool Output]: {tool_output}")
            
            # Send the result back to the model context line
            messages.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call["id"]))
        
        # Phase C: Final model generation utilizing the collected tool insights
        final_response = llm_with_tools.invoke(messages)
        print(f"🤖 [Agent Final Answer]: {final_response.content}")
    else:
        print(f"🤖 [Agent]: Handled directly without tools -> {ai_response.content}")

# =====================================================================
# 4. EXECUTE TEST SCENARIOS
# =====================================================================
if __name__ == "__main__":
    # Create the dummy file first to prevent raw initialization errors
    with open("system_status.txt", "w") as f:
        f.write("SYSTEM_STATUS: ALL SERVICES OPERATIONAL. CACHE HEALTH: 98%.")
        
    # Scenario 1: Triggers direct text response
    run_agent("Hello! Who are you?")
    
    # Scenario 2: Triggers the check_local_weather tool
    run_agent("Can you look up what the weather looks like in Frisco right now?")
    
    # Scenario 3: Triggers the disk file reader tool
    run_agent("Check my local system status file and tell me if the cache is healthy.")