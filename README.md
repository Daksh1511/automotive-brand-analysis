# Automotive brand analysis

[Open the project guide](https://daksh1511.github.io/automotive-brand-analysis/) · [View comparison data](docs/comparison.csv) · [Read the Python analysis](docs/analysis.py)

## How much can a broken quotation change brand counts?

A repeated phrase in forum quotes made two car brands look far more common than they were. The analysis compares brand reach before and after cleanup, then studies which brands appear together.

## Architecture

Forum posts → remove empty and repeated entries → repair quote artifacts → aliases and NMF topics → pairwise lift → MDS positioning

Python, pandas, NMF, scikit-learn, multidimensional scaling, NLP, LLM evaluation

## Data and method

The analysis retained 5,986 Edmunds forum posts after removing empty and duplicate entries. Each brand counts at most once per post. Pairwise lift compares observed co-occurrence with the frequency expected if the brands appeared independently.

The analysis compares literal token counts before and after removing a repeated phrase from quoted text. A separate audit compares the exact set of brands identified by lexical rules and a language model.

## Posts mentioning each token around quote cleanup

| Group | posts |
| --- | --- |
| Kia before | 1710 |
| Kia after | 27 |
| Hyundai before | 1792 |
| Hyundai after | 157 |

We measured the relative decline for each token and calculated a Wilson interval for agreement on 100 posts.

Quote cleanup cut Kia token reach by 98.42% and Hyundai by 91.24%. In a separate 100-post audit, exact brand-set agreement was 64% (Wilson 95% interval 54.2%–72.7% assuming independent posts). Agreement alone cannot establish correctness.

## Limits and next test

Forum mentions tell us about this sample of discussions. They cannot establish market share. Agreement between two methods can include mistakes shared by both.

Obtain permitted source posts and human labels, then measure precision and recall on corrupted and clean strata separately.

## Project credit

A team project by Isha Singh, Daksh M. Prajapati, Yixuan Chen, Ava Thomas and Hemanth Katragadda.

This case study includes an independent Python analysis of aggregate results or synthetic examples. The team’s original source files and raw datasets are excluded.

## Run the analysis

From the repository root, use Python 3.10 or later. No extra packages, accounts or API keys are required.

```sh
python3 docs/analysis.py
```

The script checks the comparison or demonstrates the method locally. The original model training and data collection are outside its scope.
