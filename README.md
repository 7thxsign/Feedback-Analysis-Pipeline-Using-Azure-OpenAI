# Feedback Analysis Pipeline

This project contains two feedback analysis implementations: a rule-based **Baseline Analyzer** and an **AI Analyzer** using Azure OpenAI.

## Project Structure

- `src/ai/`: Contains the AI-based analyzer (`ai_analyzer v2.py`) and prompt assets.
- `src/baseline/`: Contains the keyword-based baseline analyzer (`baseline_analyzer v2.py`).
- `config/`: Configuration files (e.g., `.env.example`).
- `data/`: Input and output data directories.

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Configuration**
   Create a `.env` file in the `config/` directory with the following variables:
   ```ini
   AZURE_OPENAI_KEY=your_key_here
   AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
   AZURE_OPENAI_DEPLOYMENT=your_deployment_name
   ```

## Usage

### Running the AI Analyzer
The AI analyzer processes feedback files using LLM calls.
```bash
python "src/ai/ai_analyzer v2.py"
```

### Running the Baseline Analyzer
The baseline analyzer uses keyword matching for quick sentiment and theme detection.
```bash
python "src/baseline/baseline_analyzer v2.py"
```

## Output
Results are saved to:
- `data/output/ai/`
- `data/output/baseline/`
