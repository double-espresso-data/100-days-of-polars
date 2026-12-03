# Hands-on 1 — Netflix catalogue EDA (Phase 2 checkpoint)

*100 Days of Polars · after Day 22. Covers everything from Phase 1 and Phase 2 (Days 1–22).*

## The brief

You have just joined the content-analytics team of a streaming company. Before anyone builds a dashboard, your lead wants an honest first look at the **Netflix catalogue export**: what is in it, how messy it is, and what it can and cannot tell us.

Your job is to deliver a **clean, typed table** and answers to a short list of business questions, written so that a teammate can rerun every step. The data is real and imperfect on purpose: dates stored as text, durations that mix minutes and seasons, missing directors and countries, and at least one column where values ended up in the wrong place.

## Dataset

- **Source:** Kaggle, ["Netflix Movies and TV Shows"](https://www.kaggle.com/datasets/shivamb/netflix-shows) (`netflix_titles.csv`, about 8.8k titles).
- **Where to put it:** `data/raw/netflix_titles.csv` (CSVs are git-ignored, like the Olist files).
- **Columns:** `show_id`, `type`, `title`, `director`, `cast`, `country`, `date_added`, `release_year`, `rating`, `duration`, `listed_in`, `description`.

## Rules

1. **Polars only** for the work. pandas is allowed only where a task asks for a comparison.
2. **No `map_elements`**, except in Part H, where the point is to compare it with the native way.
3. **No silent data loss.** Every `strict=False`, `drop_nulls` or `filter` that removes or nulls values needs a count of what it removed, next to it.
4. **Name every computed column** (keyword arguments or `alias`), and never overwrite an original column by accident.
5. **Lazy where it is natural:** the cleaning pipeline in Part G should run unchanged on a `LazyFrame`.
6. **Reproducible:** sort and set `maintain_order` / `keep=` wherever row order or the choice of row matters.

## Deliverables

1. `solution.ipynb` in this folder: runs top to bottom from a fresh kernel.
2. A cleaned table written to `data/processed/netflix_clean.parquet`.
3. A short **findings** section at the end of the notebook: 5–8 bullet points with numbers, plus a **data-quality log** listing every issue you found and what you did about it.

## Tasks

The task notebook (`tasks.ipynb`) has one empty cell per task. Each task names the **pattern** to reach for and the **Day** it comes from. There are no solutions here; that is the point.

| Part | Theme | Days |
|---|---|---|
| 0 | Load and first look | 3–5, 7 |
| A | Profiling with expressions | 9–11, 14, 15 |
| B | Types and missing data | 16, 17 |
| C | Logic and flags | 12, 13 |
| D | Conditional aggregation | 6, 18 |
| E | Sorting and top-k | 19 |
| F | Uniques and duplicates | 20 |
| G | Reusable functions and pipelines | 21 |
| H | `map_elements` vs native | 22 |
| Q | Business questions | all |

## Pattern cheat sheet

| When you need to… | Reach for | Day |
|---|---|---|
| run one rule on many columns | `pl.all()`, `pl.col(regex/dtype)`, selectors, `exclude` | 10, 11, 14 |
| name many outputs at once | `name.suffix` / `name.prefix` / `name.map` | 15 |
| label rows by rules | `pl.when().then().otherwise()` (strings in `pl.lit`) | 13 |
| parse text into numbers or dates | `cast(strict=...)`, `str.to_date(format, exact=, strict=)` | 16 |
| find what a lenient parse threw away | "had a value, now null" filter | 16 |
| fill or drop missing values | `fill_null(value / strategy)`, `drop_nulls(subset)`, `coalesce` | 17 |
| several conditional totals in one pass | `pl.col(x).filter(cond).agg()` inside `agg` | 18 |
| the best k per group | `top_k_by`, `sort_by(...).first()` | 19 |
| check a key / deduplicate | `n_unique` vs `len`, `is_duplicated`, `unique(keep=, maintain_order=)` | 20 |
| keep rules in one place | functions returning `pl.Expr`, `Expr.pipe`, `DataFrame.pipe` | 21 |
| custom per-value logic | native `str.*` first, `map_elements` last | 22 |

## Two string helpers you may use

String methods get their own phase later in the series. For this hands-on you may use these two without being expected to know them yet:

- `pl.col("x").str.strip_chars()` removes leading and trailing spaces.
- `pl.col("x").str.split(", ").list.first()` takes the first item of a comma-separated list (for example, the first listed country).

## Done when

- [ ] Every column has the right dtype (dates are `Date`, numbers are numeric).
- [ ] Every lenient cast or parse has a "what was lost" count next to it.
- [ ] The data-quality log names at least five distinct issues.
- [ ] The Part G pipeline runs on both a `DataFrame` and a `LazyFrame`.
- [ ] Every business question in Part Q has a number in the answer.
