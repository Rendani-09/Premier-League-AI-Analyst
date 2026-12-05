# Premier League AI Analyst

An AI-powered assistant that answers natural-language questions about the **2024/25 English Premier League** using calculated match statistics.

Built with **n8n, Python, Google Sheets and an OpenAI language model**, this project demonstrates how an AI agent can use a data-processing workflow as a tool instead of relying on the language model to guess statistical answers.

## Project Overview

The workflow processes 380 Premier League matches and calculates a league table for all 20 teams. A chat-based AI agent calls that workflow, retrieves structured results and explains them in response to a user's question.

Example questions:
- Who finished first in the 2024/25 Premier League?
- Compare Liverpool and Arsenal. Which had the better attack and defence?
- Which team scored the most goals?
- Which team had the best goal difference?
- How many points did Manchester City earn?

## Technology Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow automation and AI-agent orchestration |
| Python | Processing match records and calculating team statistics |
| Google Sheets | Storing the match dataset |
| OpenAI language model | Understanding questions and generating responses |

## How It Works

The project uses two n8n workflows.

### 1. EPL Statistics Workflow

1. Reads 2024/25 match records from the `E0` Google Sheets worksheet.
2. Processes home and away team results using Python.
3. Calculates matches played, wins, draws, losses, goals for, goals against, points and goal difference.
4. Sorts teams into league positions and returns structured statistics for all 20 teams.

Points use the standard league scoring system:
- Win: 3 points
- Draw: 1 point
- Loss: 0 points

### 2. Premier League AI Analyst Workflow

1. Receives a question through the n8n chat trigger.
2. Passes the question to an AI agent.
3. The agent calls the EPL statistics workflow when league data is required.
4. The workflow returns calculated team statistics.
5. The agent uses those results to generate a natural-language response.

Python handles the numerical calculations; the language model handles question interpretation and response generation.

## Architecture

```text
User question
     |
     v
n8n Chat Trigger
     |
     v
AI Agent <------> OpenAI Chat Model
     |
     | calls tool
     v
EPL Statistics Workflow
     |
     v
Google Sheets (2024/25 match data)
     |
     v
Python data processing
     |
     v
Structured statistics for 20 teams
     |
     v
AI-generated answer
```

## Example Results

| Team | Played | Won | Drawn | Lost | GF | GA | GD | Points | Position |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Liverpool | 38 | 25 | 9 | 4 | 86 | 41 | +45 | 84 | 1 |
| Arsenal | 38 | 20 | 14 | 4 | 69 | 34 | +35 | 74 | 2 |
| Manchester City | 38 | 21 | 8 | 9 | 72 | 44 | +28 | 71 | 3 |

## Testing

The assistant has been tested with questions covering league position, team comparisons and goal difference.

| Test question | Expected result |
|---|---|
| Who finished first? | Liverpool |
| Compare Liverpool and Arsenal's attack and defence. | Liverpool scored more goals; Arsenal conceded fewer. |
| Which team had the best goal difference? | Liverpool, +45 |
| How many points did Manchester City earn? | 71 |

## Current Scope and Limitations

- Covers the 2024/25 English Premier League only.
- Answers questions using the available team-level statistics.
- Does not train a machine-learning model, predict match outcomes or provide live football data.



## Author

**Rendani Muthambi**  
GitHub: [@Rendani-09](https://github.com/Rendani-09)

---

A practical exploration of AI agents, workflow automation, Python data processing and tool integration.
