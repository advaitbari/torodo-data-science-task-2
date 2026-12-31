# Task 2: Control Charts for Solar Plant Output

> **For your certificate you only need the steps in START-HERE.md.** This file describes the full version. It is optional.

Torodo Internship · Data Science · Task 2 · Level: Foundation · about 13 hours

## The situation

Dhoopkiran Mini-Grids (fictional) runs 12 small solar plants (MG-01 to MG-12) in five blocks. Each plant has solar panels, a battery bank and an inverter, and supplies one village. When a plant makes less solar energy than it should, the evening load is covered by the diesel back-up generator. Diesel costs much more than sunshine.

You can't judge a plant by its daily kWh alone, because a cloudy monsoon day gives less energy than a clear October day. So the company compares each day's meter reading with what the plant *should* have made given that day's sunshine:

**performance index (PI) = meter_kwh ÷ (irradiance_kwh_m2 × array_kwp × design_pr)**

A healthy plant has a PI close to 1.00 every day, with some day-to-day noise. Small faults, such as a blown string fuse, dust or a tired inverter, are hard to see by eye.

The operations manager wants answers before winter:

1. Which plants are **stable** (no sudden drops, slow decline or extra day-to-day swings)?
2. Which plants are **on target** (an average PI between 0.97 and 1.03)?
3. Where something went wrong, when did it start, and how much did it cost in diesel back-up?

You will answer with control charts, a list of flagged problems and a one-page memo.

## What's in the kit

| File | What it is |
| --- | --- |
| `plant_daily_log.csv` | One row per plant per day, 1 Jul to 28 Oct 2026, typed by the village operator at sunset. Columns: `date`, `plant_id`, `meter_kwh` (solar energy produced that day), `operator_code`. |
| `block_irradiance.csv` | Daily sunshine from the weather station in each of the 5 blocks. Columns: `date`, `block`, `station_id`, `irradiance_kwh_m2`. |
| `plants.csv` | The 12 plants: `village`, `block`, `array_kwp` (size of the solar array), `design_pr` (the share of the sunshine energy the plant is designed to deliver), `battery_kwh`, `inverter_model`, `commissioned_on`. |
| `backup_cost_card.csv` | What one kWh from the diesel back-up costs. The cost changed on 1 Sep. |
| `field_notes.md` | How the numbers are collected, and the operations supervisor's log for the period. Some notes matter. Some don't. |

The meter readings were typed by hand by 12 different operators. Expect the usual problems. Check the data before you chart it.

## Steps

1. **Load and check.** Count rows per plant. Look for duplicates, impossible values, odd formats, missing days and values that look copied. Keep a cleaning log: what you found, how many rows, what you did.
2. **Compute the PI.** Join each plant-day to its block's irradiance for that date and to the plant's size and design PR, then compute the PI.
3. **Set a baseline.** We suggest 1 to 31 July. For each plant, compute the centre line and limits for an individuals chart (I chart) and a moving-range chart (MR chart) of the PI. Use σ = average moving range ÷ 1.128. If the baseline itself has points outside the limits, explain what you did with them.
4. **Apply rules to the whole period.** At least: (a) one point beyond 3σ; (b) 8 points in a row on the same side of the centre line; (c) 6 points in a row steadily rising or falling; (d) a moving range above 3.267 × the average moving range. Optional: a CUSUM or EWMA chart for slow decline. With 12 plants, four months and four rules, expect a few isolated false alarms. Judge by the pattern, not by one point.
5. **Separate two questions.** *Stable?* The chart shows no special causes. *On target?* The average PI is between 0.97 and 1.03. A plant can be stable and still below target.
6. **Flag problems.** Write one row per problem in `flags.csv` with these columns: `plant_id`, `problem_type` (step, drift, more variation, below target or data entry), `first_signal` (date of the first rule break), `likely_start`, `end` (date or `ongoing`), `size` (in PI units or as a ratio of σ), `evidence` (which rule fired), `action`. An isolated single point with no follow-up is "watch", not a fault.
7. **Estimate the money.** For each plant with a lasting loss (not just extra noise), estimate how far its PI fell over the problem period. Multiply by the energy the plant should have made each day (irradiance × array_kwp × design_pr) to get lost kWh, and by the back-up cost in force that day to get rupees. Say what you compared against: the plant's own baseline, or the design target. Save as `energy_impact.csv` with: `plant_id`, `period_start`, `period_end`, `expected_kwh`, `estimated_pi_drop`, `lost_kwh`, `impact_inr`, `compared_with`.
8. **Write the memo.** `memo.md`, at most one page (about 400 words), to the operations manager. Say which two plants to send the service engineer to first and why, how much money is involved, and one change to the daily routine that would catch a problem like this within a week.

## Deliverables

One public link to a GitHub repository, or a Google Drive folder set to "Anyone with the link can view", containing:

- your notebook (`.ipynb` with outputs visible) or Python script(s)
- `charts/`: an I chart and an MR chart for every plant (small multiples are fine)
- `cleaning_log.md`
- `flags.csv`
- `energy_impact.csv`
- `memo.md`
- a short `README.md` saying how to rerun your work

## Also part of this project: Explain the chart to the person at the plant

Make a one-page guide to your charts for a technician who has never seen one: one chart with notes on it, what a signal is, and what to do first when one appears. Test it with one person who does not study data. Then run your whole work again from an empty folder by following only your README.

- **Hand in:** chart_guide.pdf or chart_guide.md (one page), and a line in the README with what the test person did not understand and what went wrong in the fresh run
- **Your reviewer checks:** The guide has no unexplained word, a real person tried it, and the work runs from an empty folder.

## How to submit

Open the link in a private or incognito window first. If it asks you to sign in, fix the sharing setting. Then paste the link into the Task 2 box on your Torodo dashboard. A person reviews every submission within 24 hours. If something needs fixing, you'll get specific notes and can resubmit.

## Acceptance criteria

Your reviewer will check:

1. The link opens without a login and all the deliverables are there.
2. Control limits come from a stated baseline period, not from the whole four months.
3. `flags.csv` names the main plant problems in the data: at least four correct, each with the right plant, problem type and an approximate start (within about a week; slow decline within a few weeks).
4. Data-entry problems are listed in the cleaning log with row counts, and kept apart from plant problems.
5. Rupee estimates for the plants with a lasting loss are close to the reviewer's reference (within ±20%), using the right back-up cost before and after 1 Sep.
6. `memo.md` is one page or less, in plain English, and names the first two plants to fix.

## Self-check before you submit

- Did you use the irradiance from the **right block and date** for every row?
- Is any plant "in control" on its chart but still below 0.97 on average?
- Did a repair mentioned in `field_notes.md` actually show up in the data?
- Does each rupee figure use the back-up cost in force on that date?
- Could an operations manager act on your memo without opening your notebook?

## Tools

Free tools only: Python 3 with pandas, NumPy and matplotlib, in Jupyter or Google Colab. A spreadsheet is fine for a first look, but the charts and numbers must come from code.

---

Data notice: all data is synthetic and created for Torodo. Dhoopkiran Mini-Grids, its plants, villages, weather stations, codes and people are fictional.
