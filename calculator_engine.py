"""Core expression evaluation for the local calculator app."""

from __future__ import annotations

import ast
import operator
from typing import Union

Number = Union[int, float]

_ALLOWED_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

_ALLOWED_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _normalize_expression(expression: str) -> str:
    if not isinstance(expression, str):
        raise ValueError("Expression must be a string.")

    cleaned = expression.strip().replace(" ", "")

    while cleaned.endswith(("=", "?")):
        cleaned = cleaned[:-1]

    if not cleaned:
        raise ValueError("Please enter a math expression.")

    return cleaned


def _evaluate_node(node: ast.AST) -> Number:
    if isinstance(node, ast.Expression):
        return _evaluate_node(node.body)

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINARY_OPERATORS:
        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)
        operation = _ALLOWED_BINARY_OPERATORS[type(node.op)]
        return operation(left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY_OPERATORS:
        operand = _evaluate_node(node.operand)
        operation = _ALLOWED_UNARY_OPERATORS[type(node.op)]
        return operation(operand)

    raise ValueError("Only +, -, *, /, decimals, and parentheses are supported.")


def evaluate_expression(expression: str) -> Number:
    """Safely evaluate a basic arithmetic expression.

    Supported features:
    - Addition, subtraction, multiplication, division
    - Parentheses
    - Decimal values
    - Optional trailing '=' or '?'
    """
    cleaned = _normalize_expression(expression)

    try:
        parsed = ast.parse(cleaned, mode="eval")
    except SyntaxError as exc:
        raise ValueError("Invalid expression. Try something like 1+2 or (3.5*4)/2.") from exc

    return _evaluate_node(parsed)
