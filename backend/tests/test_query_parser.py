import pytest

from app.services.query_parser import parse_query, Tokenizer, Parser


def test_simple_equality():
    tokens = Tokenizer("status = 'todo'").tokenize()
    assert len(tokens) == 3
    assert tokens[0].type == "IDENTIFIER"
    assert tokens[0].value == "status"
    assert tokens[1].type == "OPERATOR"
    assert tokens[1].value == "="
    assert tokens[2].type == "STRING"
    assert tokens[2].value == "todo"


def test_and_condition():
    tokens = Tokenizer("status = 'todo' AND priority = 'high'").tokenize()
    assert len(tokens) == 7
    assert tokens[3].type == "AND"

    filters, order_by = parse_query("status = 'todo' AND priority = 'high'")
    assert len(filters) == 1
    assert len(order_by) == 0


def test_in_operator():
    filters, order_by = parse_query("status IN ('todo', 'in_progress')")
    assert len(filters) == 1
    assert len(order_by) == 0


def test_order_by():
    filters, order_by = parse_query("ORDER BY created_at DESC")
    assert len(filters) == 0
    assert len(order_by) == 1


def test_complex_query():
    query = "status = 'todo' AND priority = 'high' ORDER BY created_at DESC"
    filters, order_by = parse_query(query)
    assert len(filters) >= 1
    assert len(order_by) == 1
