# MCP Basics and MCP with an LLM

Two small examples of the [Model Context Protocol](https://modelcontextprotocol.io/) (MCP):

- **`MCPBasics/`** shows the MCP primitives: a server that exposes tools, resources, and prompts, and a client that uses each of them.
- **`mcp_with_llm/`** shows an LLM agent that gets its tools from that same MCP server. It uses [Strands Agents](https://strandsagents.com/) with [Groq](https://groq.com/) as the model provider.

## Project layout

```
MCP/
├── MCPBasics/
│   ├── server.py          # MCP server (stdio): tools, resources, prompts
│   ├── client.py          # MCP client: starts server.py and calls every primitive
│   └── requirements.txt   # mcp==1.27.2
└── mcp_with_llm/
    └── agent_groq.py      # Strands agent that uses MCPBasics/server.py as its tools
```

## Setup

Requires Python 3.10 or later.

From the `MCP` folder, create and activate a virtual environment:

```
python -m venv .venv
.venv\Scripts\activate
```

Install the dependencies:

```
pip install -r MCPBasics\requirements.txt
pip install strands-agents python-dotenv
```

`strands-agents` and `python-dotenv` are needed only for `mcp_with_llm`.

For `mcp_with_llm`, create a `.env` file in `MCP\` with your Groq key:

```
GROQ_API_KEY=your_key_here
```

Optional variables:

| Variable | Default | Purpose |
|---|---|---|
| `GROQ_MODEL_ID` | `openai/gpt-oss-120b` | Groq model to use |
| `GROQ_BASE_URL` | `https://api.groq.com/openai/v1` | Any OpenAI-compatible endpoint |

Do not commit `.env`. The repository's `.gitignore` already excludes it.

## Running the MCP basics

```
cd MCPBasics
python client.py
```

The client starts `server.py` as a subprocess and prints:

- the tools (`get_weather`, `list_client_roots`)
- the resources (`courses://directory`, `greeting://{name}`)
- the prompts (`weather_report`, `generate_study_plan`)
- the result of each call

You don't run `server.py` yourself. The client launches it.

## Running the LLM agent

```
cd mcp_with_llm
python agent_groq.py
```

The agent starts `MCPBasics/server.py`, lists its tools, and asks the model about the weather in Bangalore and London. The model calls the MCP tools and writes the answer.

On Windows, if the output contains characters the console can't display, such as `≈`, set UTF-8 output first:

```
set PYTHONUTF8=1
python agent_groq.py
```

## Troubleshooting

- **`ModuleNotFoundError: No module named 'mcp'`**: the active Python doesn't have the dependencies. Activate the virtual environment and reinstall.
- **`Connection closed` in the client**: the server failed to start. Run `python MCPBasics\server.py` directly to see its error.
- **`KeyError: 'GROQ_API_KEY'`**: the key is not set. Add it to `.env` or the environment.
