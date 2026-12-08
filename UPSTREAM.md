# Upstream sources

`packages/` contains source code copied from the [OpenSTARLab](https://github.com/open-starlab) GitHub organization
(Nagoya University, Fujii Lab), imported on 2026-12-08.

| Directory | Upstream repository | Commit | PyPI version at import | License |
|---|---|---|---|---|
| `packages/PreProcessing` | https://github.com/open-starlab/PreProcessing | `b124a61968e52e1735d783b7d73509201e5c4c27` | openstarlab-preprocessing 0.1.57 | Apache-2.0 |
| `packages/Event` | https://github.com/open-starlab/Event | `0eddc88daf6b88318e5bf364e18e52051ed6ddf2` | openstarlab-event 0.1.25 | Apache-2.0 |
| `packages/RLearn` | https://github.com/open-starlab/RLearn | `e0f75ff8519e52f45f272c32956f1b098521d2cd` | openstarlab-rlearn 0.1.33 | Apache-2.0 |
| `packages/spaceEval` | https://github.com/open-starlab/spaceEval | `8172fd099e923609ef69035498d550e6aee5d502` | openstarlab-spaceEval 0.0.12 | MIT |
| `packages/PhaseLearn` | https://github.com/open-starlab/PhaseLearn | `ce99c3b3d278fb68e4a48f2e3cf799243229f02e` | openstarlab-phaselearn 0.0.2 | Apache-2.0 |

Each package keeps its original `LICENSE` file. Changes made in this repository to files under
`packages/` should be noted in the commit history (Apache-2.0 asks modified files to carry a notice of the change).

## Not included (to keep the repository small)

| Excluded path | Size | How to get it |
|---|---|---|
| `PreProcessing/data/` | ~121 MB sample data | `scripts/fetch_sample_data.ps1` |
| `RLearn/test/data/` | ~263 MB test data | `scripts/fetch_sample_data.ps1` |
| `PreProcessing/.github/`, `RLearn/.github/` | upstream CI workflows | not needed |

## Pulling upstream updates later

```powershell
git clone --depth 1 https://github.com/open-starlab/PreProcessing.git $env:TEMP\osl_PreProcessing
git -C $env:TEMP\osl_PreProcessing log -1 --format=%H
# compare / copy the changed files into packages\PreProcessing, then update the commit hash above
```
