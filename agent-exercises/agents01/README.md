# Agent Exercises

Small learning examples covering LLM tools, LangGraph, routing, parallel work, and subagents.

## Examples

| File | What it demonstrates |
| --- | --- |
| [openrouter-chat-completion.py](openrouter-chat-completion.py) | A basic chat completion using OpenRouter. |
| [groq-tool-calling-demo.py](groq-tool-calling-demo.py) | A Groq-backed model calling simple math and time tools. |
| [send-telegram-message.py](send-telegram-message.py) | Sending a Telegram message using environment-provided credentials. |
| [langgraph-sequential-workflow.ipynb](langgraph-sequential-workflow.ipynb) | A sequential LangGraph with two nodes. |
| [langgraph-parallel-branches.ipynb](langgraph-parallel-branches.ipynb) | Running graph branches in parallel. |
| [langgraph-query-router.ipynb](langgraph-query-router.ipynb) | Routing queries between a tool path and a direct model response. |
| [langgraph-date-tool-node.ipynb](langgraph-date-tool-node.ipynb) | Defining a date tool and a LangGraph `ToolNode`. |
| [langgraph-tool-calling-agent.ipynb](langgraph-tool-calling-agent.ipynb) | A graph-based agent that calls a tool and continues the model loop. |
| [math-subagent.ipynb](math-subagent.ipynb) | Delegating a math question to a subagent. |
| [parallel-math-date-subagents.ipynb](parallel-math-date-subagents.ipynb) | Running math and date subagents in parallel and combining their results. |
| [multi-tool-agents.ipynb](multi-tool-agents.ipynb) | Agents using calculation, time, web search, email, and Telegram tools. |
| [market-research-supervisor.ipynb](market-research-supervisor/market-research-supervisor.ipynb) | A supervisor coordinating sentiment and competitor research agents. |

## Setup

Use a Python environment with Jupyter. Common dependencies used across the examples include:

```text
langgraph
langchain
langchain-classic
langchain-core
langchain-openai
langchain-tavily
python-dotenv
requests
```

Not every example needs every package, and some notebooks install packages in their own cells.

## Environment variables

Set only the variables needed by the example you are running:

| Variable | Used for |
| --- | --- |
| `GROQ_API_KEY` | Groq-backed model examples. |
| `OPEN_ROUTER_API_KEY` | The OpenRouter chat example. |
| `TAVILY_API_KEY` | Web-search examples using Tavily. |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | Telegram examples. |
| `SMTP_APP_PASSWORD` | The email tool example. |

Copy [`.env.example`](.env.example) to `.env` and fill in only the values needed by the example you are running. The populated `.env` file is ignored by Git; never commit it or paste real credentials into notebook cells or outputs.

## Before running

Some tools make external requests, and the multi-tool examples can send real messages or email. Review the tool definitions and test with accounts and recipients you control.
