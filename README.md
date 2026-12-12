
# AptiMentor AI

### A Grounded Aptitude & Interview Preparation Assistant

AptiMentor AI is a Python-based AI assistant designed
to answer aptitude, quantitative mathematics, logical
reasoning, statistics and interview preparation questions.

The project focuses on building a controlled and
evaluated AI application with input guardrails,
output validation, automated evaluation and API
usage monitoring.

## Features

- AI-powered aptitude question answering.
- Input guardrails for off-topic requests.
- Basic unsafe-request detection.
- Output response validation.
- Prompt injection pattern detection.
- Automated evaluation dataset.
- Category-wise evaluation scores.
- Gemini API token usage tracking.
- Estimated API cost monitoring.
- Streamlit web interface.

## Technology Stack

- Python
- Google Gemini API
- Google GenAI SDK
- Streamlit
- JSON
- Regular Expressions
- Git and GitHub

## Project Structure

aptimentor-ai/
- app.py
- assistant.py
- guardrails.py
- evaluator.py
- cost_tracker.py
- evaluation/
  - test_cases.json
  - evaluation_results.json
  - usage_log.jsonl

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/aptimentor-ai.git

Navigate into the folder:

cd aptimentor-ai

Create a virtual environment:

python -m venv venv

Activate the environment:

Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## API Configuration

Create a .env file in the project root.

Add:

GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite

Never share your API key publicly.

## Run the Application

streamlit run app.py

## Run Evaluation

python evaluator.py

The evaluation script tests the guardrails
and saves results to:

evaluation/evaluation_results.json

## Token and Cost Monitoring

AptiMentor records:

- Input tokens
- Output tokens
- Total tokens
- Estimated API cost

Usage history is stored in:

evaluation/usage_log.jsonl

Cost estimates use configured model pricing.
Actual billing depends on the applicable API
pricing and account tier.

## Evaluation

The evaluation dataset contains 40 test cases
covering:

- Allowed aptitude questions
- Off-topic questions
- Unsafe requests
- Prompt injection attempts
- Edge cases

Actual evaluation results are stored in
evaluation/evaluation_results.json.

## Limitations

- Keyword-based guardrails may miss unfamiliar wording.
- Output validation is not a comprehensive safety filter.
- Evaluation scores measure guardrail classification,
  not complete answer correctness.
- API costs are estimates rather than billing records.

## Future Improvements

- Semantic topic classification.
- More robust safety moderation.
- Mathematical answer verification.
- Expanded evaluation datasets.
- Advanced usage analytics.

## Author

Arya Mhatre

AI & Data Science Student

## License

MIT License
