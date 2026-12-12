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

The evaluation is pending. The private Space shows the development rule.

## How to reproduce

```bash
# the one command from run.command in submission.yaml
```

<!-- GPUs it needs, the GPU type you measured on, and how many minutes it takes. -->

## What it builds on

The [experiment notes](planet/README.md) link the OpenAI checkpoint, NASA Exoplanet Archive equations,
IAU constants and NIST uncertainty guidance. The recipe uses Halo's GPT-OSS chat template.

## Limits

The synthetic catalogue supplies typed measurements. We assume circular edge-on orbits,
small planets, uniform stellar disks and independent errors. We have no results on real surveys.

## Acknowledgment

<!-- Filled once per participant, after reading the Competition Terms and the README of this branch. -->

- Rules read and accepted by: @mat092011, 2026-12-12
