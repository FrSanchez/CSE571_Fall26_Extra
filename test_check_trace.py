#This is a test of the check_trace.py script. It is meant to be a simple test for required fields in the research-agent trace format. Thank you. -This is done by Angela Brauer

#This test checks if feilds are missing, if the trace is complete and empty, and if the evidence is invalid. -Angela Brauer 

from check_trace import TRACE_FIELDS, validate_trace


def test_missing_fields():
    errors = validate_trace({})
    assert len(errors) == len(TRACE_FIELDS)


def test_complete_empty_trace():
    trace = {field: "" for field in TRACE_FIELDS}
    trace["actions"] = []
    trace["evidence"] = []
    assert validate_trace(trace) == []


def test_invalid_evidence():
    trace = {field: "" for field in TRACE_FIELDS}
    trace["evidence"] = [{"verification_label": "unknown"}]
    errors = validate_trace(trace)
    assert errors


if __name__ == "__main__":
    test_missing_fields()
    test_complete_empty_trace()
    test_invalid_evidence()
    print("PASS: All three trace-validator tests passed.")
    
#Feel free to edit and add if you would like. This is meant to be a simple test for required fields in the research-agent trace format. Thank you. -This is done by Angela Brauer