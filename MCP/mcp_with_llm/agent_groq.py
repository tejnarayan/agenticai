"""
A Strands agent that gets its tools from an MCP server, powered by Groq.

The agent starts the MCP server in MCPBasics/server.py over stdio and loads its
tools. Groq exposes an OpenAI-compatible API, so Strands' OpenAIModel talks to
it via `base_url`.

Run:  python agent_groq.py      (needs GROQ_API_KEY, or a .env file)
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from mcp import StdioServerParameters, stdio_client
from strands import Agent
from strands.models.openai import OpenAIModel
from strands.tools.mcp import MCPClient
from strands import Agent
from strands.models.openai import OpenAIModel
from strands.tools.mcp import MCPClient

# Load variables from a .env file in the working directory into the environment.
load_dotenv()

# Groq model to use; override with the GROQ_MODEL_ID environment variable.
MODEL_ID = os.getenv("GROQ_MODEL_ID", "openai/gpt-oss-120b")

model = OpenAIModel(
    client_args={
        # Read the key from the environment; raises KeyError if it is not set.
        "api_key": os.environ["GROQ_API_KEY"],
        # Groq's endpoint by default; override to use another OpenAI-compatible server.
        "base_url": os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1"),
        "max_retries": 5,  # retry dropped connections
    },
    model_id=MODEL_ID,
    # Groq reasoning models stream their thinking by default; hide it so only the answer prints.
    params={"extra_body": {"include_reasoning": False}},
)

# The MCP server script: MCP/MCPBasics/server.py, located relative to this file.
SERVER = Path(__file__).resolve().parent.parent / "MCPBasics" / "server.py"

# MCPClient takes a function that opens the transport. Here it launches the
# server as a subprocess, using the same Python interpreter that runs this script.
mcp_client = MCPClient(
    lambda: stdio_client(StdioServerParameters(command=sys.executable, args=[str(SERVER)]))
)

# Keep the MCP server connection open for the whole block.
with mcp_client:
    # Fetch the server's tools so the agent can call them.
    tools = mcp_client.list_tools_sync()
    print("Tools discovered over MCP:", [t.tool_name for t in tools])

    agent = Agent(model=model, tools=tools)
    agent("I'm flying from Bangalore to London tomorrow. What's the weather like in both cities , also whats is temperature?")
    print()
