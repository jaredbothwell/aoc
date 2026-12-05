from enum import Enum
from typing import Protocol

from aoc.utils.ints import is_integer

type Identifiers = dict[Identifier, Expression]

MASK_16 = 0xFFFF


class InfixOperator(Enum):
    AND = "&"
    OR = "|"
    LSHIFT = "<<"
    RSHIFT = ">>"


class UnaryPrefixOperator(Enum):
    NOT = "~"


type Operator = InfixOperator | UnaryPrefixOperator
type Identifiers = dict[Identifier, Expression]


class Expression(Protocol):
    computed_value: int | None

    def eval(self, id_dict: Identifiers) -> int: ...


class Identifier:
    key: str

    def __init__(self, key: str):
        self.key = key

    def eval(self, id_dict: Identifiers) -> int:
        if self not in id_dict:
            raise ValueError
        return id_dict[self].eval(id_dict)

    def __hash__(self):
        return self.key.__hash__()

    def __str__(self):
        return f"ID({self.key})"

    def __repr__(self):
        return self.__str__()

    def __eq__(self, other: object):
        return self.__hash__() == other.__hash__()


class InfixExpression(Expression):
    lhs: Expression | Identifier
    operator: InfixOperator
    rhs: Expression | Identifier

    def __init__(
        self,
        lhs: Expression | Identifier,
        op: InfixOperator,
        rhs: Expression | Identifier,
    ):
        self.lhs = lhs
        self.operator = op
        self.rhs = rhs
        self.computed_value = None

    def eval(self, id_dict: Identifiers) -> int:
        if self.computed_value is not None:
            return self.computed_value

        lhs = self.lhs.eval(id_dict)
        rhs = self.rhs.eval(id_dict)
        match self.operator:
            case InfixOperator.AND:
                self.computed_value = (lhs & rhs) & MASK_16
            case InfixOperator.OR:
                self.computed_value = (lhs | rhs) & MASK_16
            case InfixOperator.LSHIFT:
                self.computed_value = (lhs << rhs) & MASK_16
            case InfixOperator.RSHIFT:
                self.computed_value = (lhs >> rhs) & MASK_16
        return self.computed_value

    def __str__(self):
        return f"{self.lhs} {self.operator} {self.rhs} = {self.computed_value}"


class UnaryPrefixExpression(Expression):
    operator: UnaryPrefixOperator
    rhs: Expression | Identifier
    computed_value: None | int

    def __init__(self, op: UnaryPrefixOperator, rhs: Expression | Identifier):
        self.operator = op
        self.rhs = rhs
        self.computed_value = None

    def eval(self, id_dict: Identifiers) -> int:
        if self.computed_value is not None:
            return self.computed_value
        match self.operator:
            case UnaryPrefixOperator.NOT:
                self.computed_value = (~self.rhs.eval(id_dict)) & MASK_16
        return self.computed_value

    def __str__(self):
        return f"{self.operator} {self.rhs} = {self.computed_value}"


class AliasExpression(Expression):
    identifier: Identifier
    computed_value: None | int

    def __init__(self, identifier: Identifier):
        self.identifier = identifier
        self.computed_value = None

    def eval(self, id_dict: Identifiers) -> int:
        if self.computed_value is not None:
            return self.computed_value

        self.computed_value = self.identifier.eval(id_dict)
        return self.computed_value

    def __str__(self):
        return f"Alias({self.identifier}={self.computed_value})"


class ValueExpression(Expression):
    computed_value: int | None
    value: int

    def __init__(self, value: int):
        self.value = value

    def eval(self, id_dict: Identifiers) -> int:
        return self.value

    def __str__(self):
        return str(self.value)


def part1(identifiers: Identifiers) -> int:
    return identifiers[Identifier("a")].eval(identifiers)


def part2(identifiers: Identifiers) -> int:
    a = part1(identifiers)
    for k, v in identifiers.items():
        if k == Identifier("b"):
            identifiers[k] = ValueExpression(a)
        else:
            v.computed_value = None

    return identifiers[Identifier("a")].eval(identifiers)


def parse_input(input_data: str) -> Identifiers:
    lines = input_data.splitlines()
    identifiers: dict[Identifier, Expression] = {}
    for line in lines:
        exp, i = line.split(" -> ")
        identifier = Identifier(i)
        identifiers[identifier] = parse_expression(exp)
    return identifiers


def parse_expression(raw: str) -> Expression:
    groups = raw.split(" ")
    match len(groups):
        case 1:
            val = groups[0]
            if is_integer(val):
                return ValueExpression(int(groups[0]))
            else:
                return AliasExpression(Identifier(val))
        case 2:
            l, r = groups  # noqa: E741
            rhs = ValueExpression(int(r)) if is_integer(r) else Identifier(r)
            match l:
                case "NOT":
                    return UnaryPrefixExpression(UnaryPrefixOperator.NOT, rhs)
                case _:
                    raise ValueError
        case 3:
            l, op, r = groups  # noqa: E741
            lhs = ValueExpression(int(l)) if is_integer(l) else Identifier(l)
            rhs = ValueExpression(int(r)) if is_integer(r) else Identifier(r)

            match op:
                case "AND":
                    return InfixExpression(lhs, InfixOperator.AND, rhs)
                case "OR":
                    return InfixExpression(lhs, InfixOperator.OR, rhs)
                case "LSHIFT":
                    return InfixExpression(lhs, InfixOperator.LSHIFT, rhs)
                case "RSHIFT":
                    return InfixExpression(lhs, InfixOperator.RSHIFT, rhs)
                case _:
                    raise ValueError
            pass
        case _:
            raise ValueError


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
