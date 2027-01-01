# Agentic AI

Examples of agentic AI with Python: how LLM agents can use tools, work together, and follow defined workflows. The examples use [Strands Agents](https://strandsagents.com/) and run on [Groq](https://groq.com/), which has a free tier.

## Projects

### [MCP](MCP/README.md): Model Context Protocol

How an agent gets its tools from a separate server.

- **[MCPBasics/](MCP/MCPBasics/)**: a Model Context Protocol server with tools, resources, and prompts, and a client that exercises each of them.
- **[mcp_with_llm/](MCP/mcp_with_llm/)**: a Strands agent that loads its tools from the MCP server and uses them to answer a question.

### [multiagent](multiagent/README.md): Multi-agent patterns

Four notebooks, each showing a different way to coordinate several agents.

| Notebook | Pattern | What it shows |
|---|---|---|
| `01_supervisor_agent_groq.ipynb` | Supervisor and workers | One supervisor agent sends tasks to specialist worker agents. |
| `02_agent_as_tool.ipynb` | Agent as tool | Specialist agents are exposed as tools that a tutor agent can call. |
| `03_graph_pattern.ipynb` | Graph | An order-processing workflow with conditional routing, so each order follows an auditable path. |
| `04_swarm.ipynb` | Swarm | Game-design agents hand work to each other, with no central coordinator. |

## Repository layout

```
AgenticAI/
├── MCP/
│   ├── README.md
│   ├── MCPBasics/          # MCP server and client
│   └── mcp_with_llm/       # Strands agent that uses MCP tools
├── multiagent/
│   ├── README.md
│   ├── requirements-groq.txt
│   └── 01–04 notebooks     # multi-agent patterns
├── .gitignore
└── README.md
```

## Setup

Most projects need Python 3.10 or later and a free Groq API key.

1. Get a key at [console.groq.com/keys](https://console.groq.com/keys).
2. Create a `.env` file in the folder you're running from:

   ```
   GROQ_API_KEY=your_key_here
   ```

3. Follow the setup steps in the README of the project you want to run: [MCP](MCP/README.md) or [multiagent](multiagent/README.md).

Secrets and virtual environments are excluded from git by [.gitignore](.gitignore). Don't commit `.env` files.
