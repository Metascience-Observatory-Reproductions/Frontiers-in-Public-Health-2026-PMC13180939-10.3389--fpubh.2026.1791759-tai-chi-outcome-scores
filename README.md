# Reproducing data in "Tai Chi as a public health intervention: effects on stress regulation, attention, and psychological resilience in adults" with a random number generator

**Summary**
- **395 of 408** participant-level scores in the supplementary `Table_1.xlsx` (68 participants, six
  score columns) equal consecutive draws of NumPy's `np.random.seed(42)` normal generator,
  rounded to 2 decimals.
- Each column is two blocks, Tai Chi group then control group, `np.random.normal(mean, sd, 34)`,
  with round means and SDs (for example 17 and 21.5 for post-intervention stress, SD 4). The six
  columns follow each other in the stream (draws 0-407).
- The paper presents the file as its study data from a randomized controlled trial; it does not
  say any values were simulated.
- The 13 cells that differ from the draws are shifted by exactly +1, -1 or +2 (7 cells) or by
  0.01-0.39 (6 cells). With those 13 cells included, the paper's Table 4 means and SDs equal the
  spreadsheet's (24 of 24); with the unedited draws only 11 of 24 do.

## Paper

Wang N., Yang Z. "Tai Chi as a public health intervention: effects on stress regulation,
attention, and psychological resilience in adults." *Frontiers in Public Health* 2026; 14, article
1791759. [doi:10.3389/fpubh.2026.1791759](https://doi.org/10.3389/fpubh.2026.1791759) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13180939). Zhengzhou University, China.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Supplementary material is `Table_1.xlsx` (one sheet, `Sheet1`, 68 rows) and `Data_Sheet_1.pdf`.
`Table_1.xlsx` holds one row per participant: `Participant_ID`, `Group` (TCG for IDs 1-34, CG for
35-68) and `Stress_Pre`, `Stress_Post`, `Attention_Pre`, `Attention_Post`, `Resilience_Pre`,
`Resilience_Post`. `tai_chi_scores.csv` is a transcription of it.

What the paper says about the values:
- Design: "Participants were then randomly allocated using a computer-generated random sequence into
  either a Tai Chi Intervention Group (TCG, n = 34) or a Control Group (CG, n = 34)." (Section 2.1)
- Stress: "Stress regulation was assessed using the Perceived Stress Scale (PSS-10)" with "10 items
  rated on a 5-point Likert scale ranging from 0 (never) to 4 (very often)". Resilience: the
  Connor-Davidson scale, "25 items rated on a 5-point Likert scale (0 = not true at all to 4 = true
  nearly all the time)", "range: 0–100". Attention: "Attentional functioning was measured using the
  Attention Network Test (ANT)". (Sections 2.4.1-2.4.3)
- Data collection: "Participants completed the self-report questionnaires (PSS-10 and CD-RISC-25)
  in a quiet environment" (Section 2.4).
- Table 4 is captioned "Descriptive statistics (Mean ± SD) for pre- and post-intervention scores in
  Tai Chi and control groups."
- Data availability: "The original contributions presented in the study are included in the
  article/Supplementary material, further inquiries can be directed to the corresponding author."
- The text does not describe any values as simulated, synthetic or hypothetical; the only random
  element it describes is the allocation of participants.

## Finding

```python
np.random.seed(42)
for col in [Stress_Pre, Stress_Post, Attention_Pre, Attention_Post, Resilience_Pre, Resilience_Post]:
    for (mean, sd) in [TCG, CG]:                      # 34 participants each
        col_block = np.round(np.random.normal(mean, sd, 34), 2)
```

| column | TCG: mean, SD | CG: mean, SD | stream positions |
|---|---|---|---|
| Stress_Pre | 22, 4 | 22, 4 | 0-67 |
| Stress_Post | 17, 4 | 21.5, 4 | 68-135 |
| Attention_Pre | 550, 60 | 545, 60 | 136-203 |
| Attention_Post | 500, 55 | 540, 60 | 204-271 |
| Resilience_Pre | 60, 8 | 61, 8 | 272-339 |
| Resilience_Post | 70, 8 | 62, 8 | 340-407 |

- **One draw per cell, 408 cells, no gaps.** Rows are in participant order inside each block, and
  the blocks follow the sheet's column order. No stream positions are skipped.
- **Parameters.** The means and SDs are round numbers. Between pre and post, the Tai Chi group's
  mean falls 5 (stress) and 50 (attention) and rises 10 (resilience); the control group's moves
  -0.5, -5 and +1.
- **The paper does not say the values were simulated.** It presents them as measurements from 68
  participants.
- **Derived columns.** None: every score column is drawn directly; the sheet has no computed
  columns.
- `python replay.py` (NumPy only) writes `compare.csv` and prints:

      395 of 395 claimed cells reproduced (13 of 408 cells listed as not reproduced).

  It exits non-zero if a claimed cell fails, or if one of the 13 listed cells starts to match.

## Published vs generated values

Rounded to 2 decimals as printed; TCG participants 1-34, CG 35-68. `compare.csv` has all 408
pairs with the exact draws and the differences. Participant 3 (`Attention_Post`) and 35
(`Attention_Post`) are two of the 13 cells that differ.

<table>
<tr><th rowspan="2">Participant</th><th colspan="2">Stress_Pre</th><th colspan="2">Stress_Post</th><th colspan="2">Attention_Pre</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1 (TCG)</td><td>23.99</td><td>23.99</td><td>18.45</td><td>18.45</td><td>503</td><td>503.00</td></tr>
<tr><td>2 (TCG)</td><td>21.45</td><td>21.45</td><td>14.42</td><td>14.42</td><td>530.68</td><td>530.68</td></tr>
<tr><td>3 (TCG)</td><td>24.59</td><td>24.59</td><td>18.45</td><td>18.45</td><td>598.81</td><td>598.81</td></tr>
<tr><td>34 (TCG)</td><td>17.77</td><td>17.77</td><td>15.32</td><td>15.32</td><td>504.78</td><td>504.78</td></tr>
<tr><td>35 (CG)</td><td>25.29</td><td>25.29</td><td>20.13</td><td>20.13</td><td>491.63</td><td>491.63</td></tr>
<tr><td>68 (CG)</td><td>26.01</td><td>26.01</td><td>27.7</td><td>27.70</td><td>608.23</td><td>608.23</td></tr>
</table>
<table>
<tr><th rowspan="2">Participant</th><th colspan="2">Attention_Post</th><th colspan="2">Resilience_Pre</th><th colspan="2">Resilience_Post</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1 (TCG)</td><td>424.23</td><td>424.23</td><td>69.31</td><td>69.31</td><td>63.42</td><td>63.42</td></tr>
<tr><td>2 (TCG)</td><td>448.42</td><td>448.42</td><td>60.08</td><td>60.08</td><td>71.95</td><td>71.95</td></tr>
<tr><td>3 (TCG)</td><td>527.33</td><td>528.33</td><td>52.15</td><td>52.15</td><td>71.96</td><td>71.96</td></tr>
<tr><td>34 (TCG)</td><td>510.25</td><td>510.25</td><td>60.94</td><td>60.94</td><td>77.67</td><td>77.67</td></tr>
<tr><td>35 (CG)</td><td>502.29</td><td>500.29</td><td>71.22</td><td>71.22</td><td>79.23</td><td>79.23</td></tr>
<tr><td>68 (CG)</td><td>453.85</td><td>453.85</td><td>56.49</td><td>56.49</td><td>60.86</td><td>60.86</td></tr>
</table>

## Supporting observations (`python checks.py`, needs scipy)

1. **Table 4 equals the spreadsheet.** All 24 printed means and SDs are the spreadsheet's means and
   SDs of the six columns by group (24 of 24).
2. **The 13 differing cells are what makes that so.** From the unedited draws (rounded) only 11 of
   the 24 Table 4 values are equal; the other 13 differ by at most 0.07 (for example Attention
   TCG pre: 554.71 ± 55.08 from the draws, 554.74 ± 55.04 in the paper and the sheet).
3. **The 13 cells.** Seven published values are the rounded draw plus exactly +1 (2 cells), -1
   (4 cells) or +2 (1 cell), and six are shifted by -0.01, -0.07, -0.39, -0.01, +0.01 and +0.03.
   `checks.py` lists them with their draws.
4. **Table 3 equals the spreadsheet.** Shapiro-Wilk on the baseline columns gives the paper's W
   and p for all 6 group-by-variable pairs (6 of 6, for example stress TCG W 0.973, p 0.559).
5. **Table 5 does not follow from the spreadsheet.** A standard 2 x 2 mixed ANOVA on the data
   gives group x time F(1,66) = 12.29 (stress), 2.49 (attention) and 16.66 (resilience); the paper
   prints 31.12, 12.88 and 45.19. The time and group F values differ too (for example group, stress:
   18.91 against 9.84). The printed η²p values are internally consistent with the printed F values
   (F / (F + 66)), but from the data the interaction η²p is 0.16, 0.04 and 0.20, not 0.32, 0.16
   and 0.41.
6. **Table 6.** The mean changes equal the spreadsheet's (6 of 6, within 0.01), but the printed
   standard errors match the paired standard errors computed from the data to within 0.01 only for
   the three Tai Chi rows (0.99 against 1.00, 13.45 against 13.46, 1.49 against 1.49). The control
   rows differ: 1.02 against 0.97, 13.80 against 14.51, 1.54 against 1.93.
7. **The scores are not whole numbers.** The PSS-10 and CD-RISC-25 totals are sums of whole-number
   items, yet 0 of 68 values in each of the four stress and resilience columns is a whole number
   (ranges 6.52-31.35 and 44.38-82.61). Attention has 1 whole value in 136.

## Not explained

- **The 13 differing cells.** They are the rounded draw shifted by +1, -1 or +2, or by a small
  amount. The shifts are consistent with the cells having been changed after generation so that
  Table 4 comes out as printed (observation 2), but the repository does not show who changed them
  or when. Whether their small shifts (-0.01 to -0.39) share one cause with the whole-number ones
  is not known.
- **Table 5 and the Table 6 standard errors** (observations 5 and 6) have not been reproduced
  from the data under any ANOVA specification tried here (the standard mixed ANOVA only).
- **Table 1 (demographics), Table 2, Figure 1** are not in the spreadsheet and were not tested.
- **`Data_Sheet_1.pdf`**, the second supplementary file, was not available locally.
- The scale of the values (two decimals for questionnaire totals, observation 7) is not explained.

## Open checks

- Whether `Data_Sheet_1.pdf` holds the underlying individual data or the analysis output.
- Whether the journal's data-sharing records or the corresponding author can describe how the
  spreadsheet was produced; neither has been contacted.
- No earlier version of the work (preprint, thesis or conference paper) by the authors was found
  in a web search; this was not exhaustive.
- Whether another ANOVA specification reproduces Table 5.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## Technical notes

- The generator is NumPy's legacy `RandomState` normal (polar Box-Muller), `numpy_legacy:normal:even`,
  seed 42. Each block has an even length (34), so consecutive `np.random.normal(m, s, 34)` calls
  equal one `standard_normal(408)` stream scaled by each block's mean and SD.
- It is not MATLAB's or R's generator, so there is no `replay.m` or `replay.R`; the paper names
  SPSS version 23 for the analysis.
- `rngdetect`'s own replay kit split these columns into 15 blocks at the edited cells. For two
  of them it fitted non-round parameters (Resilience_Post CG `62.0002 + 8.0016 z`, Attention_Post
  CG `539.998 + 59.998 z`) because one cell inside each block is off by 0.01 (Resilience_Post row 49,
  Attention_Post row 48). With the round parameters 62 / 8 and 540 / 60 those blocks reproduce
  except for that cell, and the kit's count of 374 of 381 becomes 395 of 408 here.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.xlsx [Sheet1], column 'Stress_Pre' | `np.random.seed(42)`, then `np.random.normal(22, 4, 68)` | — | 0–67 | 68 of 68 |
| F1B2 | Table_1.xlsx [Sheet1], column 'Resilience_Post' | `np.random.seed(42)`, then `np.random.normal(70, 8, 374)` | — | 340–373 | 33 of 33 |
| F1B3 | Table_1.xlsx [Sheet1], column 'Resilience_Pre' | `np.random.seed(42)`, then `np.random.normal(60, 8, 304)` | — | 272–303 | 32 of 32 |
| F1B4 | Table_1.xlsx [Sheet1], column 'Attention_Post' | `np.random.seed(42)`, then `np.random.normal(500, 55, 238)` | — | 207–237 | 31 of 31 |
| F1B5 | Table_1.xlsx [Sheet1], column 'Resilience_Post' | `np.random.seed(42)`, then `np.random.normal(62.0002, 8.0016, 404)` | — | 374–403 | 30 of 30 |
| F1B6 | Table_1.xlsx [Sheet1], column 'Stress_Post' | `np.random.seed(42)`, then `np.random.normal(17, 4, 96)` | — | 68–95 | 28 of 28 |
| F1B7 | Table_1.xlsx [Sheet1], column 'Stress_Post' | `np.random.seed(42)`, then `np.random.normal(21.5, 4, 130)` | — | 102–129 | 28 of 28 |
| F1B8 | Table_1.xlsx [Sheet1], column 'Attention_Pre' | `np.random.seed(42)`, then `np.random.normal(550, 60, 170)` | — | 148–169 | 22 of 22 |
| F1B9 | Table_1.xlsx [Sheet1], column 'Attention_Pre' | `np.random.seed(42)`, then `np.random.normal(545, 60, 204)` | — | 184–203 | 20 of 20 |
| F1B10 | Table_1.xlsx [Sheet1], column 'Attention_Post' | `np.random.seed(42)`, then `np.random.normal(539.9984114916001, 59.997840648306685, 256)` | — | 239–255 | 10 of 17 |
| F1B11 | Table_1.xlsx [Sheet1], column 'Resilience_Pre' | `np.random.seed(42)`, then `np.random.normal(61, 8, 323)` | — | 306–322 | 17 of 17 |
| F1B12 | Table_1.xlsx [Sheet1], column 'Resilience_Pre' | `np.random.seed(42)`, then `np.random.normal(61, 8, 340)` | — | 324–339 | 16 of 16 |
| F1B13 | Table_1.xlsx [Sheet1], column 'Attention_Post' | `np.random.seed(42)`, then `np.random.normal(540, 60, 272)` | — | 257–271 | 15 of 15 |
| F1B14 | Table_1.xlsx [Sheet1], column 'Attention_Pre' | `np.random.seed(42)`, then `np.random.normal(545, 60, 183)` | — | 170–182 | 13 of 13 |
| F1B15 | Table_1.xlsx [Sheet1], column 'Attention_Pre' | `np.random.seed(42)`, then `np.random.normal(550, 60, 147)` | — | 136–146 | 11 of 11 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `tai_chi_scores.csv` | the supplementary `Table_1.xlsx`, transcribed |
| `replay.py` | regenerates the 408 cells with NumPy, writes `compare.csv`, exits non-zero on a failed claimed cell |
| `compare.csv` | published, exact generated value and difference for every cell |
| `checks.py` | recomputes the paper's Tables 3-6 from the spreadsheet and lists the 13 differing cells |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | the downloaded workbook and article XML (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declared that financial support was not received for this work and/or its publication."
