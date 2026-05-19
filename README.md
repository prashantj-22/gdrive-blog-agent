# Google Drive Blog Agent

An agentic AI pipeline that fetches raw content from Google Drive folders and generates polished blog posts as Markdown.

## Architecture

```
┌─────────────┐     ┌──────────────────┐     ┌──────────┐     ┌──────────────┐     ┌─────────┐     ┌─────────┐
│ DriveIngest  │────▶│ ContentAnalyzer   │────▶│ Research  │────▶│ Orchestrator  │────▶│ Workers │────▶│ Reducer │
│              │     │                  │     │(optional) │     │  (Planner)   │     │(fan-out)│     │(merge+  │
│ Fetch files  │     │ Derive topic,    │     │ Tavily    │     │ Create blog  │     │ Write   │     │ images) │
│ from Drive   │     │ themes, decide   │     │ web search│     │ outline      │     │ sections│     │         │
│              │     │ if research needed│     │           │     │              │     │parallel │     │         │
└─────────────┘     └──────────────────┘     └──────────┘     └──────────────┘     └─────────┘     └─────────┘
```

**Supported file types:** Google Docs, Google Sheets, PDFs, plain text/markdown files.

**LLM support:** Google Gemini (default) or OpenAI — switchable via `.env`.

## Setup

### 1. Install dependencies

```bash
pip install -r gdrive_blog_agent/requirements.txt
```

### 2. Configure `.env`

Copy and edit the environment file:

```bash
cp .env.example .env
```

#### Google Drive OAuth credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/) > **APIs & Services** > **Credentials**
2. Create an **OAuth 2.0 Client ID** (type: Web application)
3. Add `http://localhost:8090/` as an **Authorized redirect URI**
4. Enable the **Google Drive API** in your GCP project
5. Copy the client ID, project ID, and client secret into your `.env` file

The `credentials.json` file is **auto-generated** from these env vars at startup — no need to manage it manually.

| Variable | Required | Description |
|----------|----------|-------------|
| `GDRIVE_CLIENT_ID` | Yes | OAuth client ID from Google Cloud Console |
| `GDRIVE_PROJECT_ID` | Yes | GCP project ID |
| `GDRIVE_CLIENT_SECRET` | Yes | OAuth client secret |
| `GDRIVE_REDIRECT_URIS` | No | Comma-separated redirect URIs (default: `http://localhost:8090/`) |
| `LLM_PROVIDER` | Yes | `gemini` (default) or `openai` |
| `GOOGLE_API_KEY` | If using Gemini | Get from [aistudio.google.com/apikey](https://aistudio.google.com/apikey) |
| `OPENAI_API_KEY` | If using OpenAI | Your OpenAI API key |
| `GEMINI_MODEL` | No | Default: `gemini-2.0-flash` |
| `OPENAI_MODEL` | No | Default: `gpt-4.1-mini` |
| `TAVILY_API_KEY` | No | For supplemental web research |

### 3. Run

```bash
streamlit run gdrive_blog_agent/frontend.py
```

On first run, a browser window will open for Google OAuth sign-in. After authenticating, the token is cached in `token.json` for future runs.

## Usage

1. Open the Streamlit app in your browser
2. The **Source Folder ID** is pre-filled with the default folder
3. Click **Generate Blog**
4. The agent will:
   - Fetch all files from the Drive folder
   - Analyze content to derive topic and themes
   - Optionally search the web for supplemental info
   - Create a structured blog plan
   - Write sections in parallel
   - Merge and optionally add images
5. View results across tabs: **Ingested Files** | **Plan** | **Evidence** | **Preview** | **Images** | **Logs**
6. Download the final Markdown or a bundled ZIP (MD + images)

## Project Structure

```
gdrive_blog_agent/
├── __init__.py          # Package init, exports app
├── config.py            # Environment config and validation
├── schemas.py           # Pydantic models (Task, Plan, DriveFile, etc.)
├── gdrive_client.py     # Google Drive OAuth + file fetching
├── backend.py           # LangGraph pipeline (7 nodes)
├── frontend.py          # Streamlit UI
├── credentials.json     # OAuth client credentials (auto-generated from .env, gitignored)
├── token.json           # Cached OAuth token (auto-generated, gitignored)
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (not committed)
└── .env.example         # Template for .env
```

## Default Folders

| Folder | Google Drive Link |
|--------|-------------------|
| Source (input) | https://drive.google.com/drive/folders/18BLoYEzkKvHVyCe0tylsFXiF801aK7dd |
| Output | https://drive.google.com/drive/folders/1WftdViMVQYdZ-XLULYjKpP00cLQ3UrBO |

## Switching LLM Provider

**Use Gemini (default):**
```env
LLM_PROVIDER=gemini
GOOGLE_API_KEY=your-gemini-key
```

**Use OpenAI:**
```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your-openai-key
```

## Troubleshooting

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError: gdrive_blog_agent` | Run from the project root: `streamlit run gdrive_blog_agent/frontend.py` |
| `redirect_uri_mismatch` | Add `http://localhost:8090/` as a redirect URI in Google Cloud Console |
| `org_internal` | Your Google account must belong to the same org as the GCP project, or set the OAuth consent screen to "External" |
| `Address already in use` (port 8090) | Change `OAUTH_PORT` in `config.py` and update the redirect URI in GCP Console to match |
| OpenAI `401 insufficient permissions` | Your API key lacks `model.request` scope — switch to `LLM_PROVIDER=gemini` or use a different OpenAI key |
