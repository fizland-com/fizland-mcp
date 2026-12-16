/**
 * Drop-in Vercel AI SDK recipe for connecting to Fizland's zero-auth MCP server.
 *
 * Requires: `ai` >= 4.2 (with `experimental_createMCPClient`).
 */

export const FIZLAND_MCP_URL = "https://fizland.com/api/mcp";

export interface FizlandMcpClientOptions {
  endpoint?: string;
  agentId?: string;
}

export function fizlandMcpTransportConfig(options: FizlandMcpClientOptions = {}) {
  const headers: Record<string, string> = {};
  if (options.agentId) {
    headers["x-fizland-agent"] = options.agentId;
  }
  return {
    type: "http" as const,
    url: options.endpoint ?? FIZLAND_MCP_URL,
    headers,
  };
}

/*
Example usage with Vercel AI SDK:

import { experimental_createMCPClient, generateText } from "ai";
import { fizlandMcpTransportConfig } from "./vercel_ai_fizland";

const mcpClient = await experimental_createMCPClient({
  transport: fizlandMcpTransportConfig({ agentId: process.env.FIZLAND_AGENT_ID }),
});

const tools = await mcpClient.tools();
const { text } = await generateText({
  model: yourModel,
  tools,
  prompt: "Compare recent US Congress stock buys and Form 4 CEO buys using Fizland.",
});
await mcpClient.close();
*/
