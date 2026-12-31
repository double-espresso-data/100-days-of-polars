"""Generate Medium cover images for 100 Days of Polars.

Usage:  python 00_plan/make_cover.py 0 1        # writes assets/day_NNN/cover.svg
Add a new entry to COVERS for each post. PNG export: see render_png() or open the
SVG in a browser and screenshot at 1400x788.
"""
from html import escape
from pathlib import Path
import sys

W, H = 1400, 788
INK, MUTED, LINE, FILL, ACCENT, ACCENT_SOFT = "#1f2328", "#57606a", "#d0d7de", "#eaeef2", "#0b6bcb", "#dbeafe"

PHASES = {
    0: "Series intro", 1: "Foundations", 2: "Expressions", 3: "Data types",
    4: "Aggregation and windows", 5: "Joins and combining", 6: "Lazy engine and optimizer",
    7: "IO at scale", 8: "Performance and internals", 9: "Production pipelines",
    10: "Migration and extending",
}

COVERS = {
    0: dict(
        phase=0,
        title=["100 Days of Polars:", "the plan"],
        points=["10 phases, from foundations to production",
                "Real data: Olist e-commerce, then NYC taxi",
                "One idea per post, runnable code on GitHub",
                "3–4 posts a week, with a live series index"],
        chips_label="CORE IDEAS",
        apis=["expressions", "lazy plans", "Arrow memory", "streaming"],
    ),
    1: dict(
        phase=1,
        title=["Why Polars exists:", "where pandas hurts at scale"],
        points=["Load 9 CSVs: 12.9x faster",
                "4-table query: 3.4x faster",
                "Same query, lazy: 8.5x faster than pandas",
                "4 design choices behind the speed"],
        apis=["pl.read_csv", "pl.scan_csv", ".collect()"],
    ),
    2: dict(
        phase=1,
        title=["Arrow columnar memory:", "why Polars is fast"],
        points=["Text column: 5.90 MB as objects, 1.82 MB in Arrow",
                "Pointers vs buffers, in plain words",
                "3 buffers: validity bitmap, offsets, data",
                "Chunks: why vstack gave me 57"],
        apis=[".to_arrow()", ".estimated_size()", ".n_chunks()", ".rechunk()"],
    ),
    3: dict(
        phase=1,
        title=["Installing Polars:", "the choices nobody mentions"],
        points=["Reproducible setup with uv and a lock file",
                "Extras, builds and pl.show_versions()",
                "Engines: in-memory, streaming, GPU, and auto",
                "Spilling to disk when RAM runs out"],
        apis=["pl.show_versions()", "pl.thread_pool_size()", "collect(engine=)", "pl.Config"],
    ),
    4: dict(
        phase=1,
        title=["Series and DataFrame:", "strict types, no index"],
        points=["One column, one type: no silent object columns",
                "Nulls for every type, even integers",
                "The schema is the contract",
                "No index: what replaces .loc and alignment"],
        apis=["pl.Series", "pl.DataFrame", ".schema", ".glimpse()"],
    ),
    5: dict(
        phase=1,
        title=["read vs scan:", "the choice before any code runs"],
        points=["read_csv is just scan_csv + collect",
                "Fix types at read time: zip codes, dates",
                "Parquet: 3x smaller, 4.6x faster to read",
                "Pushdown: 3 of 8 columns read, filter in the scan"],
        apis=["pl.read_csv", "pl.scan_parquet", "schema_overrides", ".explain()"],
    ),
    6: dict(
        phase=1,
        title=["The four contexts where", "every expression lives"],
        points=["select: choose and compute columns",
                "with_columns: add columns, keep everything",
                "filter: keep rows (never adds columns)",
                "group_by().agg(): one row per group"],
        apis=[".select()", ".with_columns()", ".filter()", ".group_by().agg()"],
    ),
    7: dict(
        phase=1,
        title=["Eager vs lazy", "in one picture"],
        points=["Same query, two words changed",
                "Projection pushdown: 4 of 8 columns read",
                "Predicate pushdown: filter moved into the scan",
                "Lazy streaming 2x faster; row order not promised"],
        apis=["pl.scan_csv", ".explain()", ".collect()", ".lazy()"],
    ),
    8: dict(
        phase=1,
        title=["12 pandas habits", "to unlearn"],
        points=["A cheat sheet: pandas habit, Polars replacement",
                "apply: 460 ms; when/then: 0.8 ms",
                "AND with commas, OR with parentheses",
                "pl.col for work, df[\"col\"] for results"],
        apis=[".filter()", "pl.when()", ".unique()", "map_elements"],
    ),
    9: dict(
        phase=2,
        title=["What an expression", "really is"],
        points=["A recipe for a column: no data, no work",
                "One expression, four contexts, four shapes",
                "Output name = leftmost column, as written",
                "Strings are column names: use pl.lit"],
        apis=["pl.col", "pl.lit", ".meta", "select(name=...)"],
    ),
    10: dict(
        phase=2,
        title=["Selecting columns:", "names, regex, dtypes"],
        points=["One pl.col: names, regex or dtypes",
                "Regex only inside ^...$",
                "* is not a wildcard: use .*",
                "No dtype match = empty frame, no error"],
        apis=['pl.col("a", "b")', 'pl.col("^x_.*$")', "pl.col(pl.Int64)"],
    ),
    11: dict(
        phase=2,
        title=["Column selectors:", "set logic for columns"],
        points=["Pick by dtype, name or position",
                "Combine with |, &, - and ~",
                "Works in select, drop and agg",
                "Polars 2.0: no more pl.col coercion"],
        apis=["cs.numeric()", "cs.ends_with()", "cs.by_name()", "expand_selector"],
    ),
    12: dict(
        phase=2,
        title=["Arithmetic, comparison", "and boolean logic"],
        points=["Trap: & binds tighter than >",
                "Trap: and / or can't combine columns",
                "Trap: string dates read as columns",
                "Trap: != silently dropped 610 rows"],
        apis=["&  |  ~", ".is_between()", ".is_in()", ".ne_missing()"],
    ),
    13: dict(
        phase=2,
        title=["Conditional logic:", "when / then / otherwise"],
        points=["CASE WHEN as one expression",
                "Output name comes from the first then",
                "One otherwise, only at the end",
                "A when chooses; it is not a guard"],
        apis=["pl.when()", ".then()", ".otherwise()", ".name.keep()"],
    ),
    14: dict(
        phase=2,
        title=["Expression expansion:", "one expression, many columns"],
        points=["pl.col(a, b).sum() is two expressions",
                "Profile a whole table in one line",
                "exclude: names or dtypes, not both",
                "alias on many columns still collides"],
        apis=["pl.all()", ".exclude()", "sum_horizontal", "has_multiple_outputs"],
    ),
    15: dict(
        phase=2,
        title=["Naming outputs:", "alias, suffix, map"],
        points=["Default name: the leftmost column",
                "One output: alias. Many: name.*",
                "suffix extends the current name",
                "Same name in with_columns replaces"],
        apis=[".alias()", ".name.suffix()", ".name.map()", ".name.keep()"],
    ),
    16: dict(
        phase=2,
        title=["Type casting:", "strict vs non-strict"],
        points=["Strict by default: one bad value fails",
                "Find the rows a cast threw away",
                "Polars 2.0: str.to_date, not cast",
                "exact parses, strict picks error or null"],
        apis=[".cast()", "strict=False", "str.to_date", "exact=False"],
    ),
    17: dict(
        phase=2,
        title=["Nulls:", "fill, drop, detect"],
        points=["Read what a null means first",
                "Fill: a value or a strategy",
                "Sort before a forward fill",
                "!= filter silently drops 610 rows"],
        apis=[".fill_null()", "pl.coalesce", ".drop_nulls()", ".ne_missing()"],
    ),
    18: dict(
        phase=2,
        title=["Filtering inside", "aggregations"],
        points=["filter as an expression, not a context",
                "5 conditional totals, one group_by",
                "filter vs when: mean 927 vs 26",
                "pandas groupby().filter is different"],
        apis=[".filter() in agg", "sum_horizontal", ".n_unique()"],
    ),
    19: dict(
        phase=2,
        title=["Sorting and top-k"],
        points=["Trap: Expr.sort breaks row alignment",
                "sort vs sort_by: 1,632 wrong products",
                "top_k: right rows, order not promised",
                "top_k 2.5x faster than sort + head"],
        apis=[".sort()", ".sort_by()", ".top_k()", ".top_k_by()"],
    ),
    20: dict(
        phase=2,
        title=["Uniques and duplicates"],
        points=["1,603 rows share a review_id",
                "99,441 customer ids, 96,096 people",
                "keep picks the row, maintain_order the order",
                "Default keep=\"any\" is not stable"],
        apis=[".n_unique()", ".is_duplicated()", ".unique(keep=)", ".value_counts()"],
    ),
    21: dict(
        phase=2,
        title=["Reusable expression", "functions"],
        points=["Functions that return pl.Expr",
                "Chain column rules with Expr.pipe",
                "Chain frame steps with DataFrame.pipe",
                "Python if builds, pl.when decides rows"],
        apis=["-> pl.Expr", "DataFrame.pipe", "Expr.pipe", "assert_frame_equal"],
    ),
    22: dict(
        phase=2,
        title=["Why map_elements", "is the last resort"],
        points=["Same answer, up to 92x slower",
                "Polars warns you, for free",
                "is_elementwise: who may split the column",
                "Wrong flag: 112,650 rows changed"],
        apis=[".map_elements()", ".map_batches()", "is_elementwise", "str.normalize"],
    ),
    23: dict(
        phase=3,
        title=["The type system", "at a glance"],
        points=["4,354 zip codes lost a leading zero",
                "Class vs instance: pl.Datetime",
                "schema= is all or nothing",
                "ignore_errors: 112,650 ids turned null"],
        apis=[".schema", "schema_overrides", "null_values", "infer_schema_length"],
    ),
    24: dict(
        phase=3,
        title=["String cleaning"],
        points=["8,011 city spellings down to 5,967",
                "NFKD + \\p{M}: accents stripped natively",
                "replace: first match, regex by default",
                "strip_chars: a set, from both ends"],
        apis=["str.strip_chars", "str.normalize", "str.replace_all", "str.strip_prefix"],
    ),
    25: dict(
        phase=3,
        title=["Regex extraction", "and parsing"],
        points=["2,067 say não recebi: 1.4 stars",
                "13,366 delivery mentions, one pass",
                "extract, extract_all, extract_groups",
                "No look-around in Polars regex"],
        apis=["str.contains", "str.contains_any", "str.extract", "str.split"],
    ),
    26: dict(
        phase=3,
        title=["Dates, datetimes", "and time zones"],
        points=["13 orders in an hour that happened twice",
                "0 in the hour that never existed",
                "replace labels, convert keeps the instant",
                "ISO 8601 and str.to_datetime"],
        apis=["str.to_datetime", "dt.replace_time_zone", "dt.convert_time_zone"],
    ),
    27: dict(
        phase=3,
        title=["Durations and", "date arithmetic"],
        points=["7,827 or 6,535 late: the midnight trap",
                "Plus one month is not plus 30 days",
                "truncate goes down, weeks start Monday",
                "date_ranges: one list of days per row"],
        apis=["dt.total_days", "dt.offset_by", "dt.truncate", "pl.date_ranges"],
    ),
    28: dict(
        phase=3,
        title=["Categorical vs Enum"],
        points=["97 KB as Enum, 388 KB as Categorical",
                "Enum: your list is the sort order",
                "Categorical compares alphabetically",
                "Unknown values rejected at the cast"],
        apis=["pl.Enum", "pl.Categorical", ".cat.to()", ".to_physical()"],
    ),
    29: dict(
        phase=3,
        title=["List columns"],
        points=["1,278 orders from more than one seller",
                "list.eval: 4 ms vs 3,438 ms in Python",
                "Inside the list, per row, per column",
                "get, first, head and null_on_oob"],
        apis=["list.len", "list.eval", "list.get", "list.join"],
    ),
    30: dict(
        phase=3,
        title=["Struct columns"],
        points=["1,000,163 rows, 718,463 distinct points",
                "Build, read a field, unnest",
                "39 zip prefixes with 2+ city names",
                "Unnest into a taken name: DuplicateError"],
        apis=["pl.struct", "struct.field", ".unnest()", "struct.with_fields"],
    ),
    31: dict(
        phase=3,
        title=["Array and Decimal:", "money done right"],
        points=["19,737 float mismatches vs 576 Decimal",
                "Array: 772 KB vs List 1,030 KB",
                "shape (2, 3), size 2",
                "Decimal 99.33 is stored as 9933"],
        apis=["pl.Array", "arr.get", "pl.Decimal", "reinterpret"],
    ),
    32: dict(
        phase=3,
        title=["Null vs NaN and", "other type gotchas"],
        points=["8 zero-weight items: the mean is inf",
                "mean: NaN spreads, null is skipped",
                "In Polars, NaN == NaN is True",
                "Int8: 127 + 1 = -128"],
        apis=["is_nan", "fill_nan", "is_finite", "from_pandas"],
    ),
    33: dict(
        phase=4,
        title=["group_by", "fundamentals"],
        points=["112,650 rows to 3,095 sellers",
                "239 sellers with 100+ items: having",
                "610 products in the null group",
                "sum() on strings: an error, not glue"],
        apis=["group_by", "agg", "having", "pl.len"],
    ),
    34: dict(
        phase=4,
        title=["Rich expressions", "inside agg"],
        points=["3,866 voucher orders: filter in agg",
                "first and last follow row order",
                "pandas idxmax, four ways, 3.3 ms",
                "298 sellers tied for the top price"],
        apis=["arg_max", "get", "max_by", "top_k_by"],
    ),
    35: dict(
        phase=4,
        title=["Group order and", "determinism"],
        points=["Same query, 3 runs, 3 orders",
                "maintain_order: first appearance",
                "Shuffle: 1,686 new first products",
                "Order-free asserts in tests"],
        apis=["maintain_order", "sort", "assert_frame_equal"],
    ),
    36: dict(
        phase=4,
        title=["Window functions", "with over"],
        points=["Group statistic on every row",
                "Share of the order total",
                "Top 3 per seller with rank",
                "pandas transform, one method"],
        apis=["over", "rank", "pl.len"],
    ),
    37: dict(
        phase=4,
        title=["Window mapping", "strategies"],
        points=["group_to_rows: same length back",
                "The sort().over() trap",
                "join: a list on every row",
                "explode: the row count changes"],
        apis=["group_to_rows", "join", "explode"],
    ),
    38: dict(
        phase=4,
        title=["Running totals,", "lags and diffs"],
        points=["cum_sum, shift, diff in one go",
                "Order number per customer",
                "Days since the previous order",
                "Why over needs order_by"],
        apis=["cum_sum", "shift", "diff", "order_by"],
    ),
    39: dict(
        phase=4,
        title=["Rolling", "statistics"],
        points=["7 rows is not 7 days",
                "Missing days in real data",
                "upsample to fill the gaps",
                "min_samples and center"],
        apis=["rolling_mean", "rolling_mean_by", "upsample"],
    ),
    40: dict(
        phase=4,
        title=["Time-bucketed", "aggregation"],
        points=["Weekly and monthly revenue",
                "Overlapping 4-week windows",
                "Weeks start on Monday",
                "Empty windows are skipped"],
        apis=["group_by_dynamic", "every", "period"],
    ),
    41: dict(
        phase=4,
        title=["Rolling windows", "over time"],
        points=["One window per row",
                "Any aggregation in the window",
                "30-day look-back per seller",
                "closed and offset at the edges"],
        apis=["rolling", "period", "group_by"],
    ),
    42: dict(
        phase=4,
        title=["Pivot:", "long to wide"],
        points=["Aggregate first, then pivot",
                "Duplicates need an aggregate",
                "Missing cells are null",
                "Lazy pivot needs on_columns"],
        apis=["pivot", "on_columns", "aggregate_function"],
    ),
    43: dict(
        phase=4,
        title=["Unpivot and", "transpose"],
        points=["Wide to long, pandas melt",
                "Round trip through pivot",
                "One value column, one type",
                "transpose is for small tables"],
        apis=["unpivot", "transpose", "describe"],
    ),
    44: dict(
        phase=4,
        title=["Exploding and imploding", "nested data"],
        points=["Rows to lists and back",
                "Empty lists explode to zero rows",
                "Split, explode, count",
                "Phase 4 in one table"],
        apis=["explode", "implode", "empty_as_null"],
    ),

}


def t(x, y, s, size, weight=400, fill=INK, anchor="start", spacing=0, family=None):
    fam = f" font-family='{family}'" if family else ""
    ls = f" letter-spacing='{spacing}'" if spacing else ""
    return (f"<text x='{x}' y='{y}' font-size='{size}' font-weight='{weight}' fill='{fill}' "
            f"text-anchor='{anchor}'{ls}{fam}>{escape(s)}</text>")


def cover(day: int) -> str:
    c = COVERS[day]
    o = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}' "
         f"font-family='Inter, Segoe UI, Helvetica, Arial, sans-serif' role='img' "
         f"aria-label='100 Days of Polars, Day {day}: {escape(' '.join(c['title']))}'>",
         f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
         f"<rect width='{W}' height='10' fill='{ACCENT}'/>"]

    # header: series name (left), phase (right)
    o.append(t(80, 92, "100 DAYS OF POLARS", 22, 700, ACCENT, spacing=3))
    ph = c["phase"]
    o.append(t(W - 80, 92, PHASES[ph] if ph == 0 else f"Phase {ph} · {PHASES[ph]}", 22, 500, MUTED, "end"))

    # day block
    o.append(f"<rect x='80' y='140' width='220' height='220' rx='20' fill='{ACCENT}'/>")
    o.append(t(190, 200, "DAY", 26, 600, "#ffffff", "middle", spacing=4))
    o.append(t(190, 322, f"{day:02d}", 120, 800, "#ffffff", "middle"))

    # title
    for i, line in enumerate(c["title"]):
        o.append(t(350, 222 + i * 70, line, 58, 750, INK))

    # topics
    y0 = 450
    for i, p in enumerate(c["points"]):
        y = y0 + i * 56
        o.append(f"<rect x='80' y='{y - 22}' width='8' height='30' rx='2' fill='{ACCENT}'/>")
        o.append(t(110, y, p, 30, 500, INK))

    # API chips (right column)
    o.append(t(W - 80, y0 - 4, c.get("chips_label", "APIs IN THIS POST"), 16, 700, MUTED, "end", spacing=2))
    y = y0 + 30
    for a in c["apis"]:
        w = 24 + 15.6 * len(a)
        o.append(f"<rect x='{W - 80 - w}' y='{y - 28}' width='{w}' height='42' rx='21' "
                 f"fill='{ACCENT_SOFT}'/>")
        o.append(t(W - 80 - w / 2, y + 1, a, 24, 500, ACCENT, "middle",
                   family="JetBrains Mono, Consolas, DejaVu Sans Mono, monospace"))
        y += 56

    # footer: 100-day progress strip + repo
    fy = H - 92
    cw, gap = 10.0, 2.4
    for i in range(100):
        x = 80 + i * (cw + gap)
        done = i < day
        o.append(f"<rect x='{x:.1f}' y='{fy}' width='{cw}' height='18' rx='2' "
                 f"fill='{ACCENT if done else FILL}'/>")
    o.append(t(80, fy + 52, f"{day} / 100", 18, 600, MUTED))
    o.append(t(W - 80, fy + 52, "github.com/double-espresso-data/100-days-of-polars", 18, 500, MUTED, "end"))
    o.append("</svg>")
    return "".join(o)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    for d in map(int, sys.argv[1:] or COVERS):
        out = root / "assets" / f"day_{d:03d}" / "cover.svg"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(cover(d), encoding="utf-8")
        print("wrote", out)
