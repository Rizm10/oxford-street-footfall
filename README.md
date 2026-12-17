# London's three high streets: footfall recovery

**How did Oxford Street, Regent Street and Bond Street compare with their historical footfall levels?**

![Three high streets, indexed footfall change](footfall_comparison.png)

## Findings

| Street | 2006 index | November 2024 reported index | Change |
|---|---:|---:|---:|
| Oxford Street | 100 | 57 | −43% |
| Regent Street | 100 | 83 | −17% |
| Bond Street | 100 | 98 | −2% |

Oxford Street's decline was 26 percentage points larger than Regent Street's and 41 points larger than Bond Street's. The different outcomes suggest that city-wide changes alone are not a complete explanation. They do not prove any particular cause.

## Data and method

The three observations are transcribed from [Greater London Authority, Mayoral Decision MD3394, §1.2](https://www.london.gov.uk/md3394-designation-mayoral-development-area-and-establishment-mayoral-development-corporation-oxford), which references the November 2024 New West End Company footfall benchmark relative to 2006. The [TfL consultation](https://haveyoursay.tfl.gov.uk/oxford-street?s=08) reports the equivalent index levels. Each street has its own baseline of 100; percentage change is calculated as (reported index − baseline index) / baseline index × 100. The figures are rounded as published.

Run:

```sh
python -m pip install -r requirements.txt
python analyse.py
```

The script validates the three distinct observations, calculates percent change, writes `results.csv`, and generates PNG and SVG charts.

## Plausible explanations to investigate

- Changes in online shopping and the disruption caused by the pandemic, both noted in the GLA's assessment. These affected all three streets, not just Oxford Street.
- Differences in the retail and leisure mix and the pedestrian environment; the [Oxford Street 2030 report](https://www.newwestend.com/wp-content/uploads/2024/03/Oxford-Street-2030-Report.pdf) discusses the loss of anchor stores and changes in visitor expectations.
- Accessibility changes and investment in public spaces may have affected each street differently. The same report discusses the Elizabeth line and Bond Street public-realm works.

These are hypotheses and context, not estimated causal effects.

## A more recent development

[City Hall's 9 November 2026 release](https://www.london.gov.uk/overwhelmingly-positive-impact-first-week-oxford-street-pedestrianisation-hailed-mayor-london-sadiq) reported 16% more visitors during the first week of pedestrianisation in a defined traffic-free section compared with the corresponding 2025 October half-term. This is an encouraging short-term observation, not an annual or whole-street figure; it cannot be chained to the 2006–2024 index.

## Limitations

- This is a comparison of published benchmarks, not a pre/post-COVID annual time series. Intermediate years and raw pedestrian counts were not available from the cited source.
- The index compares each street with its own past level. It does not compare absolute footfall volumes between streets.
- The November 2024 benchmark should not be described as 2026 footfall. The consultation footnote refers to 2024 year-to-date data.
- No causal model or counterfactual is estimated here. Changes in tourist visits, retail mix, street design, and commuting may overlap.
