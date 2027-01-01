# Multi-Agent Patterns

Four notebooks, each showing a different way to coordinate several [Strands Agents](https://strandsagents.com/) agents. The models run on [Groq](https://groq.com/), which has a free tier.

| Notebook | Pattern | Example task |
|---|---|---|
| [01_supervisor_agent_groq.ipynb](01_supervisor_agent_groq.ipynb) | Supervisor and workers | Market research on a company or topic |
| [02_agent_as_tool.ipynb](02_agent_as_tool.ipynb) | Agent as tool | A teacher delegating to subject tutors |
| [03_graph_pattern.ipynb](03_graph_pattern.ipynb) | Graph | Order processing with fixed, auditable routes |
| [04_swarm.ipynb](04_swarm.ipynb) | Swarm | Game level design by agents that hand work to each other |

## 01: Supervisor and workers

One supervisor agent receives a question, decides which specialists are needed, and delegates to them. Each specialist is a separate agent with its own prompt.

- **`news_agent`**: recent news and industry developments.
- **`financial_agent`**: financial metrics and performance data.
- **`sentiment_agent`**: market sentiment.
- **`research_supervisor`**: plans the work, calls the specialists, and combines their results into one answer.

The specialists use these tools:

- `web_search`: a Tavily web search that returns the top 3 results.
- `get_stock_price`: current price and key metrics from Yahoo Finance (`yfinance`, no key needed).
- `get_alpha_vantage_quote`: the latest quote from Alpha Vantage. Needs `ALPHA_VANTAGE_API_KEY`.

The notebook asks the supervisor one question about Indian news and prints the answer. `TAVILY_API_KEY` is needed for news and sentiment searches. The notebook warns you if it's missing.

## 02: Agent as tool

A teacher agent answers student questions by delegating to specialist tutors. Each specialist is passed into the teacher's `tools=[...]` list, so Strands exposes it as a callable tool named after the agent.

- **`math_tutor`**: solves equations and explains math step by step.
- **`writing_coach`**: helps with writing, grammar, and essay structure.
- **`science_helper`**: explains scientific ideas in simple terms.
- **`teacher`**: never answers directly. It picks the right tutor, then presents that tutor's answer to the student.

The agent's `description` is what the teacher reads to choose a tutor, so it's written to say when to call each one.

## 03: Graph pattern

An order-processing workflow where the routing is in code, not in the model. Each decision is a plain Python function, so every path can be audited.

```
                    ┌─ HIGH_VALUE ──→ Manual Review ─┐
Risk Analyzer ──────┼─ SUSPICIOUS ──→ Fraud Check ───┼──→ Inventory ──┬─ IN_STOCK ─────→ Shipping
                    └─ LOW_RISK ─────────────────────┘               └─ OUT_OF_STOCK ─→ Refund
```

- The **risk analyzer** ends its answer with a fixed line, `RISK_CATEGORY: ...`.
- The **inventory agent** ends its answer with `STOCK_STATUS: ...`.
- The routing functions read only that last line, so an explanation that mentions another category can't send the order the wrong way.

The notebook runs three sample orders (high value, low risk, and suspicious) and prints the path each one takes.

## 04: Swarm

Game-design agents hand work to each other with no central coordinator. The path through the work isn't decided in advance. It emerges from what each agent does.

- **`level_designer`**: layouts, environments, and visuals. Entry point.
- **`narrative_designer`**: story elements, backstories, and atmosphere.
- **`difficulty_balancer`**: difficulty, enemy placement, and pacing.
- **`game_designer`**: playtests the design and gives the final summary.

Each agent can call `handoff_to_agent` to pass the task to another agent, with a message. The swarm has limits so it can't loop forever:

- `max_handoffs` and `max_iterations` (20 each) stop the run after too many steps.
- `repetitive_handoff_detection_window` (8) and `repetitive_handoff_min_unique_agents` (3) stop two agents from passing the work back and forth.
- `execution_timeout` (1200 seconds) and `node_timeout` (300 seconds per agent) cap the run time.

## Setup

Requires Python 3.10 or later.

1. Create a `.env` file in this folder with your Groq key:

   ```
   GROQ_API_KEY=your_key_here
   ```

   Get a free key at [console.groq.com/keys](https://console.groq.com/keys). Optional keys:

   - `TAVILY_API_KEY`: needed for web search in notebook 01.
   - `ALPHA_VANTAGE_API_KEY`: optional in notebook 01. Without it, stock data comes from Yahoo Finance.

   Don't commit `.env`. The repository's `.gitignore` excludes it.

2. Create a virtual environment and install the dependencies. From this folder:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements-groq.txt
   ```

   The notebooks also run `%pip install -r requirements-groq.txt` in their second cell, so you can skip step 2 if you run that cell in a kernel that uses this venv.

3. Open a notebook in VS Code and select `.venv\Scripts\python.exe` as the kernel.

4. Run the cells in order.

## Optional settings

| Variable | Default | Purpose |
|---|---|---|
| `GROQ_MODEL_ID` | `openai/gpt-oss-120b` | Groq model to use |
| `GROQ_BASE_URL` | `https://api.groq.com/openai/v1` | Any OpenAI-compatible endpoint |

## Notes

- Every notebook makes live calls to the Groq API, so each run uses your API quota. Notebook 01 also uses Tavily and Alpha Vantage quotas.
- Results vary from run to run, because the model decides the answers and, in notebook 04, the handoff order.
