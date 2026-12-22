import json
import math


def calculate(a: float, b: float, op: str) -> float:
    """Calculate the result of an arithmetic operation."""
    if op == "add":
        return a + b
    if op in ("sub", "subtract"):
        return a - b
    if op in ("mul", "multiply"):
        return a * b
    if op in ("div", "divide"):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    raise ValueError(f"Unsupported operation: {op}")


def lambda_handler(event, context):
    """Serve calculator requests from API Gateway proxy events."""
    try:
        if event.get("body") is not None:
            params = json.loads(event["body"])
        else:
            params = event.get("pathParameters") or event.get("queryStringParameters") or {}

        if not isinstance(params, dict) or not {"a", "b", "op"} <= params.keys():
            raise ValueError("Required parameters: a, b, and op")
        op = params["op"]
        if not isinstance(op, str):
            raise ValueError("Operation must be a string")
        a, b = float(params["a"]), float(params["b"])
        if not all(map(math.isfinite, (a, b))):
            raise ValueError("Operands must be finite numbers")
        result = calculate(a, b, op)
        if not math.isfinite(result):
            raise ValueError("Result must be finite")
        status, body = 200, {"a": a, "b": b, "op": op, "result": result}
    except (TypeError, ValueError, OverflowError) as ex:
        status, body = 400, {"error": str(ex)}

    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }
