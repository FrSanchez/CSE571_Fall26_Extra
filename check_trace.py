#check_trace.py
import json
import sys
from pathlib import Path

# Required fields based on team's research-agent trace format. 
TRACE_FIELDS = [
    "question", "started_at", "completed_at",
    "search_count", "retrieval_count",
    "actions", "evidence", "answer"
]

EVIDENCE_FIELDS = [
    "claim", "source_title", "url",
    "retrieval_timestamp", "supporting_quote",
    "source_quality", "verification_label",
    "verification_reason"
]

VALID_LABELS = {"supported", "contradicted", "insufficient"}


def validate_trace(trace):
    """Check whether a research trace has required fields."""
    errors = []

    if not isinstance(trace, dict):
        return ["Trace must be a JSON object."]

    for field in TRACE_FIELDS:
        if field not in trace:
            errors.append(f"Missing trace field: {field}")

    evidence = trace.get("evidence", [])
    if not isinstance(evidence, list):
        errors.append("Evidence must be a list.")
    else:
        for number, record in enumerate(evidence, 1):
            if not isinstance(record, dict):
                errors.append(f"Evidence {number} is not an object.")
                continue
            for field in EVIDENCE_FIELDS:
                if not record.get(field):
                    errors.append(f"Evidence {number}: missing {field}")
            if record.get("verification_label") not in VALID_LABELS:
                errors.append(f"Evidence {number}: invalid label")

    return errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python check_trace.py path/to/trace.json")
        return 1

    try:
        trace = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"Cannot read trace: {error}")
        return 1

    errors = validate_trace(trace)
    if errors:
        print("Trace validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PASS: Required trace and evidence fields are present.")
    print(f"Evidence records: {len(trace['evidence'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

    #Anyone, feel free to edit or add to this script. It is meant to be a simple check for required fields in the research-agent trace format. Thank you. -This is done by Angela Brauer 