import re
from typing import Any

from sqlalchemy import and_, or_, asc, desc
from sqlalchemy.orm import Query

from app.models.issue import Issue


class Token:
    def __init__(self, type_: str, value: Any):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, {self.value!r})"


class Tokenizer:
    KEYWORDS = {"AND", "OR", "IN", "ORDER", "BY", "ASC", "DESC", "NOT"}
    OPERATORS = {"=", "!=", ">", "<", ">=", "<=", "~"}

    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.tokens: list[Token] = []

    def tokenize(self) -> list[Token]:
        while self.pos < len(self.text):
            if self.text[self.pos].isspace():
                self.pos += 1
                continue

            if self.text[self.pos] == "'":
                self.tokens.append(self._read_string())
                continue

            if self.text[self.pos] == "(":
                self.tokens.append(Token("LPAREN", "("))
                self.pos += 1
                continue

            if self.text[self.pos] == ")":
                self.tokens.append(Token("RPAREN", ")"))
                self.pos += 1
                continue

            if self.text[self.pos] == ",":
                self.tokens.append(Token("COMMA", ","))
                self.pos += 1
                continue

            two_char = self.text[self.pos:self.pos + 2]
            if two_char in ("!=", ">=", "<="):
                self.tokens.append(Token("OPERATOR", two_char))
                self.pos += 2
                continue

            if self.text[self.pos] in "=><~":
                self.tokens.append(Token("OPERATOR", self.text[self.pos]))
                self.pos += 1
                continue

            word = self._read_word()
            if word.upper() in self.KEYWORDS:
                self.tokens.append(Token(word.upper(), word.upper()))
            else:
                self.tokens.append(Token("IDENTIFIER", word))

        return self.tokens

    def _read_string(self) -> Token:
        self.pos += 1
        start = self.pos
        while self.pos < len(self.text) and self.text[self.pos] != "'":
            self.pos += 1
        value = self.text[start:self.pos]
        self.pos += 1
        return Token("STRING", value)

    def _read_word(self) -> str:
        start = self.pos
        while self.pos < len(self.text) and (self.text[self.pos].isalnum() or self.text[self.pos] in "_.-"):
            self.pos += 1
        return self.text[start:self.pos]


FIELD_MAP = {
    "status": Issue.status,
    "priority": Issue.priority,
    "assignee": Issue.assignee_id,
    "reporter": Issue.reporter_id,
    "type": Issue.issue_type,
    "issue_type": Issue.issue_type,
    "project": Issue.project_id,
    "sprint": Issue.sprint_id,
    "epic": Issue.epic_id,
    "story_points": Issue.story_points,
    "created_at": Issue.created_at,
    "updated_at": Issue.updated_at,
    "due_date": Issue.due_date,
    "key": Issue.key,
    "title": Issue.title,
}

ORDER_FIELD_MAP = {
    "created_at": Issue.created_at,
    "updated_at": Issue.updated_at,
    "priority": Issue.priority,
    "status": Issue.status,
    "story_points": Issue.story_points,
    "due_date": Issue.due_date,
    "title": Issue.title,
    "key": Issue.key,
}


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    def peek(self) -> Token | None:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def consume(self) -> Token:
        token = self.tokens[self.pos]
        self.pos += 1
        return token

    def expect(self, type_: str) -> Token:
        token = self.consume()
        if token.type != type_:
            raise ValueError(f"Expected {type_}, got {token.type}")
        return token

    def parse(self) -> tuple[list, list]:
        filters = []
        order_by = []

        if self.pos < len(self.tokens):
            peeked = self.peek()
            if peeked and peeked.type not in ("ORDER",):
                filters = self.parse_expression()

        while self.pos < len(self.tokens):
            peeked = self.peek()
            if peeked and peeked.type == "ORDER":
                self.consume()
                self.expect("BY")
                order_by = self.parse_order_by()
            else:
                break

        return filters, order_by

    def parse_expression(self) -> list:
        left = self.parse_condition()

        while self.pos < len(self.tokens):
            peeked = self.peek()
            if peeked and peeked.type in ("AND", "OR"):
                op = self.consume()
                right = self.parse_condition()
                if op.type == "AND":
                    left = [and_(left[0] if isinstance(left, list) and len(left) == 1 else and_(*left),
                                 right[0] if isinstance(right, list) and len(right) == 1 else and_(*right))]
                else:
                    left = [or_(left[0] if isinstance(left, list) and len(left) == 1 else and_(*left),
                                right[0] if isinstance(right, list) and len(right) == 1 else and_(*right))]
            else:
                break

        return left

    def parse_condition(self) -> list:
        field_token = self.consume()
        field_name = field_token.value.lower()

        if field_name not in FIELD_MAP:
            raise ValueError(f"Unknown field: {field_name}")

        column = FIELD_MAP[field_name]

        peeked = self.peek()
        if peeked and peeked.type == "IN":
            self.consume()
            self.expect("LPAREN")
            values = []
            while True:
                val_token = self.consume()
                values.append(val_token.value)
                peeked = self.peek()
                if peeked and peeked.type == "COMMA":
                    self.consume()
                else:
                    break
            self.expect("RPAREN")
            return [column.in_(values)]

        op_token = self.expect("OPERATOR")
        val_token = self.consume()
        value = val_token.value

        if op_token.value == "=":
            return [column == value]
        elif op_token.value == "!=":
            return [column != value]
        elif op_token.value == ">":
            return [column > value]
        elif op_token.value == "<":
            return [column < value]
        elif op_token.value == ">=":
            return [column >= value]
        elif op_token.value == "<=":
            return [column <= value]
        elif op_token.value == "~":
            return [column.ilike(f"%{value}%")]
        else:
            raise ValueError(f"Unknown operator: {op_token.value}")

    def parse_order_by(self) -> list:
        order_clauses = []
        while self.pos < len(self.tokens):
            field_token = self.consume()
            field_name = field_token.value.lower()
            if field_name not in ORDER_FIELD_MAP:
                raise ValueError(f"Unknown order field: {field_name}")

            column = ORDER_FIELD_MAP[field_name]
            direction = asc

            peeked = self.peek()
            if peeked and peeked.type in ("ASC", "DESC"):
                dir_token = self.consume()
                if dir_token.type == "DESC":
                    direction = desc

            order_clauses.append(direction(column))

            peeked = self.peek()
            if peeked and peeked.type == "COMMA":
                self.consume()
            else:
                break

        return order_clauses


def parse_query(query_string: str) -> tuple[list, list]:
    tokenizer = Tokenizer(query_string)
    tokens = tokenizer.tokenize()
    parser = Parser(tokens)
    return parser.parse()
