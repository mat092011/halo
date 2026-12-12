# Planet Hunter

<!-- One page at most. Keep this file and submission.yaml in the same commit with matching measurements. -->

## Track

- Track: ft-gpt-oss
- Model: openai/gpt-oss-20b
- Best-use track: modal
- Team lead: @mat092011
- Branch of the public fork for the final code: planet-v2

## What changed and why

An observing note can replace a result recorded elsewhere. Halo trained a LoRA adapter
to choose the measurements that still count. A fixed calculator estimates planet mass
and radius and checks claims. We locked the model before generating the test survey.

## Result

One H200, BF16, training seed 8219, maximum length 768, evaluation batch 8.
A pair needs four correct choices on both versions. The main score uses one reading order.

| Pairs solved | Base | Earlier D | Varied |
| --- | ---: | ---: | ---: |
| Survey of 360 | 2 | 117 | 306 |
| Decisions in another note, of 180 | 0 | 12 | 153 |
| Separate field set of 20 | 0 | 7 | 7 |
| Later [order study](planet/study/extension/README.md) of 60 | 2 | 37 | 56 |
| Later [placement study](planet/study/distance/README.md) of 64 | 0 | 1 | 12 |

Seeds 18731, 25609 and 34963 gave 1, 0 and 1 of 120 pairs on the base and 99, 106 and 101
on Varied. Repeating training with seed 14557 gave 289 of 360. Unsupported estimates
fell from 192 to 29 of 682. ARC labels rose from 250 to 262 of 299, with 10 losses.

## How to reproduce

```bash
python -m competition.planet.study.reproduce
```

The slowest cached run took 3.4875 minutes on one H200. See the [run guide](planet/study/RUN.md),
[measurements](planet/study/results/) and [writeup](https://huggingface.co/spaces/mat092011/planet-hunter-evidence).

## What it builds on

[GPT-OSS](https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee),
[Halo](https://github.com/whitecircle/halo/tree/f46dfdbb0bd1217101ed308fd449485d0602d01e),
[archive equations](https://exoplanetarchive.ipac.caltech.edu/docs/poet_calculations.html),
[IAU](https://doi.org/10.3847/0004-6256/152/2/41), [NIST](https://physics.nist.gov/cuu/Uncertainty/combination.html),
[ARC](https://huggingface.co/datasets/allenai/ai2_arc/tree/210d026faf9955653af8916fad021475a3f00453)
and the [archive table and papers](planet/study/ARCHIVE.md).

## Limits

The logs are fictional and use typed menus. On the first 20 field pairs Varied made 5
unsupported estimates of 10 against 1 for D. The catalogue reviews were simulated.
The order study had one candidate in 96 of 180 unchanged groups. Agreement prevented one
unsupported estimate and lost ten correct estimates. The four new fits solved 24 to 33
of 64 placement pairs and lost survey pairs at both seeds. We have no model scores on
real observing notes.

## Acknowledgment

<!-- Filled once per participant, after reading the Competition Terms and the README of this branch. -->

- Rules read and accepted by: @mat092011, 2026-12-12
