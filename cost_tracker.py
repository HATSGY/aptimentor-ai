
import json
from pathlib import Path
from datetime import datetime, timezone

# Gemini 3.5 Flash-Lite standard paid-tier pricing
INPUT_PRICE_PER_MILLION = 0.30
OUTPUT_PRICE_PER_MILLION = 2.50

LOG_FILE = Path(__file__).parent / "evaluation" / "usage_log.jsonl"


def track_usage(usage_metadata, model):

    input_tokens = usage_metadata.prompt_token_count or 0
    output_tokens = usage_metadata.candidates_token_count or 0
    thinking_tokens = usage_metadata.thoughts_token_count or 0
    total_tokens = usage_metadata.total_token_count or 0

    # Include thinking tokens in billable output estimate
    billable_output = output_tokens + thinking_tokens

    input_cost = (
        input_tokens / 1_000_000
    ) * INPUT_PRICE_PER_MILLION

    output_cost = (
        billable_output / 1_000_000
    ) * OUTPUT_PRICE_PER_MILLION

    total_cost = input_cost + output_cost

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "model": model,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "thinking_tokens": thinking_tokens,
        "total_tokens": total_tokens,
        "estimated_input_cost_usd": round(input_cost, 10),
        "estimated_output_cost_usd": round(output_cost, 10),
        "estimated_total_cost_usd": round(total_cost, 10)
    }

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")

    return record
