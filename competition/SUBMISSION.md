# Planet Hunter

<!-- One page at most. This file says in words what submission.yaml says in fields, so keep the two in step:
update this file in the same commit as the manifest, and state no number here that the manifest does not hold. -->

## Track

- Track: ft-gpt-oss
- Model: openai/gpt-oss-20b
- Best-use track: modal
- Team lead: @mat092011
- Planned public branch: space

## What changed and why

GPT-OSS selects the records that still count after a change in an observing log.
A fixed calculator estimates a planet's mass and radius, then checks the reported values.
We train the selector with Halo LoRA on a Modal H200.

## Result

On the three matched survey draws, the base solved 8 of 180 pairs and the adapter solved 152.
Unsupported estimates fell from 108 to 14 out of 317 missing quantities. On separate cases
written by Codex the adapter solved 8 of 16 pairs, up from 0. It missed all 4 replacement pairs.

## How to reproduce

Run on one H200 from the root of the space branch. The command checks the
[adapter](https://huggingface.co/mat092011/halo-planet-hunter) files against their recorded hashes.

```bash
python -m competition.planet.reproduce
```

See the [writeup](https://huggingface.co/spaces/mat092011/halo-planet-hunter)
and [measurement logs](planet/results/). The recorded time includes loading cached weights.

## What it builds on

The [experiment notes](planet/README.md) link the OpenAI checkpoint, NASA Exoplanet Archive equations,
IAU constants and NIST uncertainty guidance. The recipe uses Halo's GPT-OSS chat template.

## Limits

The synthetic catalogue supplies typed measurements. We assume circular edge-on orbits,
small planets, uniform stellar disks and independent errors. We have no results on real surveys.

## Acknowledgment

<!-- Filled once per participant, after reading the Competition Terms and the README of this branch. -->

- Rules read and accepted by: @mat092011, 2026-12-12
