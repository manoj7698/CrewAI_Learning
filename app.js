import { ChatOllama } from "@langchain/ollama";
import { tool } from "@langchain/core/tools";
import { z } from "zod"; 
import fs from "fs";

// =====================================================================
// 1. INITIALIZE LOCAL LLM
// =====================================================================
const llm = new ChatOllama({
  model: "llama3.1", 
  temperature: 0,
  baseUrl: "http://localhost:11434",
});

// =====================================================================
// 2. DEFINE SYSTEM TOOLS
// =====================================================================

const checkLocalWeather = tool(
  (input) => {
    const city = input.city.toLowerCase();
    if (city.includes("frisco")) {
      return "Frisco, TX: Clear sky, 78°F (25°C). Humidity 45%.";
    }
    return `${input.city}: Partly cloudy, 68°F (20°C).`;
  },
  {
    name: "check_local_weather",
    description: "Checks the current live weather metrics for a specified city name.",
    schema: z.object({
      city: z.string().describe("The name of the city to look up"),
    }),
  }
);

const readSystemStatusFile = tool(
  () => {
    const logPath = "system_status.txt";
    if (!fs.existsSync(logPath)) {
      return "Error: File 'system_status.txt' not found on disk.";
    }
    return fs.readFileSync(logPath, "utf8");
  },
  {
    name: "read_system_status_file",
    description: "Reads the localized system status log file from the local disk path.",
    schema: z.object({}), 
  }
);

const toolsList = [checkLocalWeather, readSystemStatusFile];
const llmWithTools = llm.bindTools(toolsList);

// =====================================================================
// 3. EXECUTING THE REACTION LOOP
// =====================================================================
async function runAgent(userPrompt) {
  console.log(`\n[User]: ${userPrompt}`);
  
  const response = await llmWithTools.invoke([["user", userPrompt]]);
  
  if (response.tool_calls && response.tool_calls.length > 0) {
    const toolCall = response.tool_calls[0];
    console.log(`🤖 [Agent]: Decided to execute tool -> '${toolCall.name}'`);
    
    const selectedTool = toolsList.find(t => t.name === toolCall.name);
    const toolOutput = await selectedTool.invoke(toolCall);
    
    console.log(`⚙️ [System Tool Output]: ${toolOutput.content}`);
    
    const finalResponse = await llmWithTools.invoke([
      ["user", userPrompt],
      response,
      toolOutput
    ]);
    
    console.log(`🤖 [Agent Final Answer]: ${finalResponse.content}`);
  } else {
    console.log(`🤖 [Agent]: Handled directly -> ${response.content}`);
  }
}

// =====================================================================
// 4. EXECUTE SCENARIOS
// =====================================================================
async function main() {
  fs.writeFileSync("system_status.txt", "SYSTEM_STATUS: ALL SERVICES OPERATIONAL. CACHE HEALTH: 98%.");

  await runAgent("Hello! Who are you?");
  await runAgent("Can you look up what the weather looks like in Frisco right now?");
  await runAgent("Check my local system status file and tell me if the cache is healthy.");
}

main();