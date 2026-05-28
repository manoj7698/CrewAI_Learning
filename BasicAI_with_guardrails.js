/**
 * =====================================================================
 * 🚀 WORKSPACE METADATA: WEEK 1 AGENT PLAYGROUND
 * =====================================================================
 * 
 * PURPOSES & KEY OBJECTIVES:
 * 1. Local AI Execution: Uses 'Ollama' to run a completely offline 'llama3.1' 
 *    inference engine without exposing or uploading workspace data externally.
 * 2. ReAct Architectural Design: Implements the 'Reasoning and Action' design 
 *    pattern, translating unstructured user text inputs into precise local
 *    software functionality outputs.
 * 3. Intelligent Dual-Instance Routing: Solves the common local 8B model 
 *    "eager function-calling" flaw. Uses a lightweight 'Gatekeeper' instance 
 *    (llmBare) to evaluate intent before granting execution rights to the 
 *    tool-bound 'Specialist' instance (llmWithTools).
 * 
 * CORE CAPABILITIES (INTEGRATED SYSTEM TOOLS):
 * - Tool A (check_local_weather): Intercepts geographical strings, parsing them
 *   dynamically against localized parameters via an explicit Zod validation schema.
 * - Tool B (read_system_status_file): Bridges the AI to the local machine file
 *   system, executing native disk-reads ('fs.readFileSync') on local text files.
 * 
 * RUNTIME REQUIREMENTS:
 * - Runtime Engine: Node.js (v22+ or v24+ recommended)
 * - Active Local Listener: Ollama Desktop Application running on 'http://localhost:11434'
 * - Active Model Weights: llama3.1 ('ollama pull llama3.1')
 * =====================================================================
 */

import { ChatOllama } from "@langchain/ollama";
import { tool } from "@langchain/core/tools";
import { z } from "zod"; 
import fs from "fs";
import readline from "readline";

// =====================================================================
// 1. DEFINE STANDALONE TOOLS LIST
// =====================================================================
const myTools = [
  tool(
    (input) => {
      const city = input.city.toLowerCase();
      if (city.includes("frisco")) return "Frisco, TX: Clear sky, 78°F (25°C). Humidity 45%.";
      return `${input.city}: Partly cloudy, 68°F (20°C).`;
    },
    {
      name: "check_local_weather",
      description: "Checks the current live weather metrics for a specified city name.",
      schema: z.object({ city: z.string().describe("The name of the city to look up") }),
    }
  ),
  tool(
    () => {
      const logPath = "system_status.txt";
      if (!fs.existsSync(logPath)) return "Error: File 'system_status.txt' not found.";
      return fs.readFileSync(logPath, "utf8");
    },
    {
      name: "read_system_status_file",
      description: "Reads the localized system status log file from the local disk path.",
      schema: z.object({}), 
    }
  )
];

// =====================================================================
// 2. INITIALIZE DUAL OLLAMA INSTANCES
// =====================================================================

// Instance A: The base conversational layer (The Router Gatekeeper)
const llmBare = new ChatOllama({
  model: "llama3.1",
  temperature: 0,
  baseUrl: "http://localhost:11434",
});

// Instance B: The specialist layer bound to our global tools list
const llmWithTools = llmBare.bindTools(myTools);

// =====================================================================
// 3. THE INTELLIGENT ROUTER SYSTEM PROMPT
// =====================================================================
const ROUTER_PROMPT = `Analyze the user's input. Your sole task is to determine if the user is explicitly requesting live external weather information, or explicitly asking to read system/log/cache files.

You must respond with EXACTLY one word:
- Output "TOOL" if they explicitly asked for weather data or file logs.
- Output "CHAT" for everything else (math equations, greeting, general knowledge, coding).

Do not include any punctuation, explanation, or extra words. Just output "TOOL" or "CHAT".`;

// =====================================================================
// 4. RUN THE ROUTED WORKFLOW
// =====================================================================
async function runAgent(userPrompt) {
  if (!userPrompt.trim()) return;

  // Step A: Ask the unconfused, bare router to categorize the query intent
  const routingCheck = await llmBare.invoke([
    ["system", ROUTER_PROMPT],
    ["user", userPrompt]
  ]);
  
  const intent = routingCheck.content.trim().toUpperCase();

  // Step B: Route based on the clean intent categorization
  if (intent.includes("TOOL")) {
    // Pass execution to the specialized tool-bound instance
    const response = await llmWithTools.invoke([["user", userPrompt]]);
    
    if (response.tool_calls && response.tool_calls.length > 0) {
      const toolCall = response.tool_calls[0];
      console.log(`\n🤖 [Agent Router]: Route -> SPECIALIST (Executing Tool: '${toolCall.name}')`);
      
      const selectedTool = myTools.find(t => t.name === toolCall.name);
      const toolOutput = await selectedTool.invoke(toolCall);
      
      console.log(`⚙️ [System Tool Output]: ${toolOutput.content}`);
      
      const finalResponse = await llmWithTools.invoke([
        ["user", userPrompt],
        response,
        toolOutput
      ]);
      console.log(`\n🤖 [Agent Final Answer]: ${finalResponse.content}\n`);
    }
  } else {
    // Route -> Pure chat execution loop (Math, Greetings, etc.)
    console.log(`\n🤖 [Agent Router]: Route -> CONVERSATIONAL`);
    const directResponse = await llmBare.invoke([["user", userPrompt]]);
    console.log(`\n🤖 [Agent Final Answer]: ${directResponse.content}\n`);
  }
}

// =====================================================================
// 5. INTERACTIVE TERMINAL LOOP
// =====================================================================
function startTerminalInterface() {
  fs.writeFileSync("system_status.txt", "SYSTEM_STATUS: ALL SERVICES OPERATIONAL. CACHE HEALTH: 98%.");

  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });

  console.log("====================================================");
  console.log("🚀 Routed Local Agent Playground Initialized!");
  console.log("Type your prompt below. Type 'exit' to quit.");
  console.log("====================================================\n");

  const promptUser = () => {
    rl.question("You > ", async (input) => {
      if (input.trim().toLowerCase() === "exit") {
        rl.close();
        process.exit(0);
      }
      try {
        await runAgent(input);
      } catch (error) {
        console.error("\n❌ Execution Error:", error.message, "\n");
      }
      promptUser();
    });
  };

  promptUser();
}

startTerminalInterface();