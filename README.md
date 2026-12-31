# Final Grade Calculator

A Python command-line calculator with Turkish prompts. Enter your midterm score, midterm weight, target average and minimum final exam score. The program computes the lowest whole-number final score that meets both requirements.

## Run

Use Python 3.8 or later. No extra packages are needed.

```sh
python main.py
```

## Example

A midterm score of 64 with a 40% weight contributes 25.6 points. To reach 60 with a 60% final and a minimum final score of 50, you need **58**. A 57 gives 59.8, while a 58 gives 60.4.

## Assumptions

- Scores and percentages are whole numbers from 0 to 100. The midterm weight is at most 99% so the final always counts.
- The final weight is calculated automatically. Enter 0 if there is no minimum final score.
- The weighted average is compared to the target before rounding. The calculator flags unreachable targets.
- Curved grading, attendance rules and additional assessments are outside this calculation.
