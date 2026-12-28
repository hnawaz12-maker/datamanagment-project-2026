"""Read the named blocks of sql/queries.sql so each query lives in one place."""
import re
from decimal import Decimal

import pandas as pd
from sqlalchemy import text

from src.config import ROOT


def load_queries(path=ROOT / "sql" / "queries.sql"):
    queries, name, buf = {}, None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"--\s*name:\s*(\w+)", line)
        if m:
            if name:
                queries[name] = "\n".join(buf).strip()
            name, buf = m.group(1), []
        elif name and not line.strip().startswith("--"):
            buf.append(line)
    if name:
        queries[name] = "\n".join(buf).strip()
    return queries


def to_numbers(df):
    """MySQL DECIMAL columns arrive as Python Decimal objects: turn them into floats."""
    for col in df.columns:
        values = df[col].dropna()
        if len(values) and values.map(lambda v: isinstance(v, Decimal)).all():
            df[col] = pd.to_numeric(df[col], errors="coerce").astype(float)
    return df


def run(engine, name, **params):
    sql = load_queries()[name].rstrip(";")
    with engine.connect() as conn:
        return to_numbers(pd.read_sql(text(sql), conn, params=params or None))
