# One-Way ANOVA Project

This project performs a one-way ANOVA for three groups:
- Method A
- Method B
- Method C

It computes:
- group means
- sum of squares (between and within)
- degrees of freedom
- mean squares
- F-value
- p-value
- hypothesis test decision at alpha = 0.05

## Files

- `one_way_anova.py`: main Python script
- `README.md`: run instructions and project notes

## Requirements

- Python 3.9+ (recommended)
- No external libraries required for the main script

Optional:
- SciPy (only for verification output)

## How To Run

From this folder, run:

```powershell
python one_way_anova.py
```

## Expected Output (Current Data)

- Mean A: 87.85
- Mean B: 79.85
- Mean C: 94.85
- F-value: 241.746659
- p-value: 1.438e-28
- Decision: Reject H0 (at least one mean is different)

## Interpretation

Because p-value < 0.05, reject the null hypothesis.
There is a statistically significant difference among the three method means.
Method C has the highest average score.

## Assignment Mapping

This supports the assignment objectives:
- Perform one-way ANOVA
- Interpret F-value and p-value
- Make a data-driven conclusion

## How To Change Data

Open `one_way_anova.py` and edit the lists in `main()`:
- `method_a = [...]`
- `method_b = [...]`
- `method_c = [...]`

Then rerun:

```powershell
python one_way_anova.py
```

## Optional: SciPy Verification

Install SciPy:

```powershell
pip install scipy
```

When SciPy is installed, the script prints an additional check using:
- `scipy.stats.f_oneway`

## Excel Notes (for Method A in assignment)

Use Excel Data Analysis ToolPak:
1. Put Method A, Method B, Method C in separate columns with headers.
2. Go to Data -> Data Analysis -> ANOVA: Single Factor.
3. Input Range: include labels and all rows.
4. Grouped By: Columns.
5. Check Labels in First Row.
6. Alpha: 0.05.
7. Choose Output Range and run.

## Troubleshooting

- If `python` is not recognized, install Python and check "Add Python to PATH".
- If SciPy install fails, the script still runs without SciPy.
- Ensure you run the command in the same folder as `one_way_anova.py`.

## Due Date Reminder

Project due date in prompt: April 15, 2026.
