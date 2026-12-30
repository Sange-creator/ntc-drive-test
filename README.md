# Nepal Telecom drive test | Kathmandu Valley

How can handover success exceed 98% while the share of strong 4G readings falls below 85%? Each metric counts a different population. This small Python study reproduces two figures from the Nepal Telecommunications Authority (NTA) drive test conducted on weekdays from 15–21 September 2026.

![Distribution of Nepal Telecom RSRP readings](results/coverage.svg)

## Start on macOS

Unzip the folder, open Terminal in it and run these commands. Python 3.9 or later is enough for the core lab. All calculations run locally.

```bash
python3 learn.py
python3 -m unittest -v
open results/coverage.svg
```

The lesson asks you to predict each result before revealing the arithmetic. Run `python3 analyze.py` anytime to regenerate the CSV and chart without questions.

## Trace each number

[Original NTA report](https://nta.gov.np/uploads/contents/NTA%20Report%20NT%20and%20NCell%20DT.pdf) · [NTA publication index](https://nta.gov.np/page/quality-of-service)

| Input | Printed page | PDF page | Meaning |
|---|---:|---:|---|
| data/handovers.csv | 2 | 4 | §5.1.1.4 lists completed and failed handovers during call testing. The table does not isolate LTE handovers. |
| data/rsrp.csv | 5 | 7 | §5.1.4.3 groups 4G reference signal received power into five ranges in dBm. |
| Comparison figures | 11–12 | 13–14 | §6 rows 4 and 20 give the published percentages and thresholds. |

The CSVs contain selected aggregate counts transcribed from the public report. NTA and operator representatives performed the drive test. This AI-assisted teaching project includes no subscriber records, original field measurements by the repository author or reconstructed event logs.

### Optional source check

With Poppler installed (`brew install poppler` on a Mac with Homebrew), run the following from this folder. The checker verifies the PDF version by SHA-256 and extracts both sets of counts. A changed file requires manual review.

```bash
curl -fL 'https://nta.gov.np/uploads/contents/NTA%20Report%20NT%20and%20NCell%20DT.pdf' -o nta.pdf
python3 verify_pdf.py nta.pdf
```

## Interpret the results

- **Mobility.** 1,905 / (1,905 + 23) = 98.81%. This exceeds the 98% benchmark by 0.81 percentage points. Dividing by calls would be misleading because a connected call can move between cells several times.
- **Coverage.** (5,002 + 6,565 + 7,052) / 22,537 = 82.62%. This falls 2.38 percentage points below the 85% comparison level. NTA lists multiple thresholds and marks this result in red. The report prints shared bin endpoints. We follow its grouping at −95 dBm and cannot resolve exact ties.
- **Sampling.** A slow stretch of road could contribute many readings. The sample share cannot be converted into a fraction of Kathmandu's area or population.
- **Inference.** Neither table says which signal readings occurred during the 23 failures. Estimating failure probability from RSRP or training a handover classifier would require linked observations.

## Two-hour study plan

1. **20 minutes** — Open the report and find each input by hand. Explain why −80 dBm is stronger than −100 dBm. A 20 dB difference corresponds to a 100-fold power ratio.
2. **25 minutes** — Run the lesson. Read the two CSV files and follow one row through read_counts, coverage and ratio in analyze.py.
3. **25 minutes** — Compare the −95 and −87 dBm splits. Explain why 5,002 readings switch groups while the physical network stays the same.
4. **30 minutes** — Make your own extension. Add a function that returns lower and upper percentage bounds for −90 dBm. Use the counts above −87 for the lower bound and include the entire straddling bin for the upper bound. Write a unit test for each bound. Use learn.py to check your answer.
5. **20 minutes** — Write FINDINGS.md in your own words. Explain the two denominators, one limitation, and what you would collect next. Ask an AI reviewer to challenge each inference against the two CSVs. Keep only claims you can defend.

### Next experiment

To investigate recurrent mobility failures, request authorized time-aligned handover attempts, outcomes, source/target cell pseudonyms, radio measurements and cell utilization across repeated drives. Compare failure rates by load and radio conditions on separate routes or days. Keep any synthetic simulations in a separate dataset.

## Publish from your Mac

Use a fresh extracted folder. Review the code first. Install Git and GitHub CLI if needed. Run `bash Publish.command`. It tests the analysis, asks for GitHub sign-in when needed, shows the destination and waits for you to type **publish**. It creates a private repository called ntc-drive-test. No PDF is staged. To include your own notes in the first commit, run `git init -b main` and `git add FINDINGS.md` before the script. Review all staged files before confirming. Change visibility on GitHub only when ready.
