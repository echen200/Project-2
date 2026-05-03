from __future__ import annotations
import sys
import csv
from typing import *
from dataclasses import dataclass
import unittest
import math

sys.setrecursionlimit(10_000)

EXPECTED_LABELS = [
    "country",
    "year",
    "electricity_and_heat_co2_emissions",
    "electricity_and_heat_co2_emissions_per_capita",
    "energy_co2_emissions",
    "energy_co2_emissions_per_capita",
    "total_co2_emissions_excluding_lucf",
    "total_co2_emissions_excluding_lucf_per_capita",
]

@dataclass(frozen=True)
class Row:
    country: str
    year: int
    electricity_and_heat_co2_emissions: Optional[float]
    electricity_and_heat_co2_emissions_per_capita: Optional[float]
    energy_co2_emissions: Optional[float]
    energy_co2_emissions_per_capita: Optional[float]
    total_co2_emissions_excluding_lucf: Optional[float]
    total_co2_emissions_excluding_lucf_per_capita: Optional[float]

@dataclass(frozen=True)
class Node:
    value: Row
    next: Optional[Node]

def maybe_float(s: str) -> Optional[float]:
    if s == "":
        return None
    return float(s)

def parse_row(fields: list[str]) -> Row:
    return Row(
        fields[0],
        int(fields[1]),
        maybe_float(fields[2]),
        maybe_float(fields[3]),
        maybe_float(fields[4]),
        maybe_float(fields[5]),
        maybe_float(fields[6]),
        maybe_float(fields[7]),
    )

def build(rows: list[Row]) -> Optional[Node]:
    if rows == []:
        return None
    return Node(rows[0], build(rows[1:]))

def read_csv_lines(filename: str) -> Optional[Node]:
    with open(filename, newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        if header != EXPECTED_LABELS:
            raise ValueError("bad header")
        return build([parse_row(row) for row in reader])

def listlen(data: Optional[Node]) -> int:
    if data is None:
        return 0
    return 1 + listlen(data.next)

def compare(a: Union[str, int, float], comparison: str, b: Union[str, int, float]) -> bool:
    if comparison == "equal":
        return a == b
    if comparison == "less_than":
        return a < b
    if comparison == "greater_than":
        return a > b
    raise ValueError("bad comparison")

def filter_rows(data: Optional[Node], field_name: str, comparison: str, value: Union[str, float, int]) -> Optional[Node]:
    if data is None:
        return None
    rest = filter_rows(data.next, field_name, comparison, value)
    item = getattr(data.value, field_name)
    if item is None:
        return rest
    if field_name == "country" and comparison != "equal":
        raise ValueError("bad comparison")
    if compare(item, comparison, value):
        return Node(data.value, rest)
    return rest
