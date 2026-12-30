# Lecture 11 — completed tasks

## Included
- **Task 1:** Overview now has `Over time`, `Where`, and `Who` tabs. The Where tab contains a latest-selected-year state profit-margin choropleth (orange–white–blue, centred on zero) and a sorted regional horizontal margin bar (blue for profit, orange for loss). Both chart titles include the selected year.
- **Task 2:** Added `app_pages/discounts.py`, registered it under Diagnose in `app.py`, and implemented the three requested KPI cards.

## Expected folder layout

Keep `data/superstore.csv` at the project root and place this `week11` folder beside `data`:

```text
project/
  data/
    superstore.csv
  week11/
    app.py
    utils.py
    requirements.txt
    app_pages/
      overview.py
      products.py
      discounts.py
```

The `utils.py` in this folder loads and prepares the Superstore CSV, including the `state_code` field. If your instructor's existing `utils.py` already contains `load_data()` and `state_code`, you can keep that file and merge only the page changes.

## Run

From the `week11` directory:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Notes
- Task 2 uses the currently selected order year, matching the year filter on the other pages.
- “Share of sales sold at a discount” is calculated as sales on lines where `discount > 0`, divided by all sales in the selected year.
- The margin delta is the discounted-line margin minus the full-price-line margin, shown in percentage points.
- The loss-making order-line KPI counts rows where `profit < 0`.
