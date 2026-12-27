# Personalized Story Generator

A Streamlit application that creates short stories from a reader profile, genre, character, and optional custom plot. It demonstrates a modular Python structure and integrations with multiple LLM providers.

## Features

- Two story modes: personalized recommendation and custom story generation.
- Reader age groups with genre options that change by selected age group.
- Character input or a randomly generated character.
- Configurable genre, LLM provider, and target word count.
- Provider integrations for OpenAI, Google Gemini, Anthropic Claude, xAI Grok, and OpenRouter.
- Environment-based API credentials rather than hard-coded keys.

## Tech Stack

- Python
- Streamlit
- OpenAI Python SDK
- Google Gen AI SDK
- Anthropic Python SDK
- python-dotenv

## Project Structure

```text
.
├── app.py
├── utils.py
├── requirements.txt
├── .env.example
└── .gitignore
```

- `app.py` contains the Streamlit interface and session-state handling.
- `utils.py` contains genre selection, prompt construction, character selection, and provider routing.
- `.env.example` documents the environment variables used by the app.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/bornaketabi/Personalized-Story-Generator.git
cd Personalized-Story-Generator
```

### 2. Create and activate a virtual environment

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure API keys

Copy `.env.example` to `.env` and add the key(s) for the provider(s) you intend to use.

```bash
cp .env.example .env
```

On Windows, use:

```powershell
Copy-Item .env.example .env
```

The application reads these variables:

| Provider | Environment variable |
|---|---|
| OpenAI | `OPENAI_API_KEY` |
| Google Gemini | `GEMINI_API_KEY` |
| Anthropic | `ANTHROPIC_API_KEY` |
| xAI Grok | `XAI_API_KEY` |
| OpenRouter | `OPEN_ROUTER_API_KEY` |

Configure only the provider you intend to use. Never commit your real `.env` file or API keys.

### 5. Run the application

```bash
streamlit run app.py
```

## How It Works

1. Select a reader age group in the sidebar.
2. Choose either **Recommended Story** or **Custom Story**.
3. Select a genre and an available LLM provider.
4. Optionally enter a main character or generate one randomly.
5. For a custom story, provide a plot idea and choose the target word count.
6. Generate the story.

The prompt builder combines the selected options with a sample reader profile and adds age-related instructions to the prompt.

## Current Limitations

- Reader preferences and reading history are demo data stored in Streamlit session state. They are not real user accounts and are not persisted in a database.
- Age-related restrictions are prompt instructions, not a dedicated content moderation or child-safety system.
- Each provider requires a valid API key. Model availability and pricing may change.
- The project has not been presented as a production-ready service.

## Roadmap

- [ ] Add automated tests for prompt construction and provider routing.
- [ ] Improve structured error handling and provider-specific diagnostics.
- [ ] Make reader profiles configurable rather than relying on sample data.
- [ ] Add persistent storage for preferences and reading history.
- [ ] Add a dedicated safety and moderation layer.
- [ ] Add screenshots and a hosted demo.

## License

No license has been specified. Please contact the repository owner before reusing this project.
