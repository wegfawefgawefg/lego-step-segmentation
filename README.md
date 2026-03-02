# lego-step-segmentation
an attempt was made at one point. 

## Origin Story

The original idea someone proposed to me was: train an AI to solve LEGO.

My response was that the core bottleneck is data collection.

To train a model on assembly behavior, we would likely need a very large dataset of step-to-step transitions (on the order of hundreds of thousands, and more realistically millions). Before any of that, we first need to solve:

1. Segmentation: isolate each instruction step panel (number + parts + arrows/additions).
2. Ordering: map those panels into the correct step sequence.
3. Dataset extraction at scale from many instruction pages.

Only then do we get a usable training corpus.

## Original Hypothesis (2025)

At the time, I posited that a general model ("GPT") could probably perform segmentation directly.

We attempted that in the original pass. It did not work reliably, even after a few tries.

## What Changed By 2026

On the current date, **March 2, 2026**, GPT-5.3 Codex can successfully do this task in practice.

In this repo session, it:

1. Generated a coordinate grid overlay as an intermediate tool.
2. Eyeballed and iteratively adjusted bounding boxes.
3. Re-checked outputs over multiple loops.

Result: not mathematically perfect, but with safety padding around each step, it appears good enough that a practical pipeline could likely reach around a **90% segmentation success rate** on similar pages.

That level of reliability could be enough to bootstrap large-scale data collection, given enough tokens/money and human QA.

## Broader Take

My current view:

- Within roughly one year, this specific segmentation capability became effectively "free" in a generalist model workflow.
- Over a 10-year horizon, I suspect a generalist model will naturally gain the ability to solve LEGO construction tasks end-to-end, including building toward arbitrary target shapes (possibly even CAD-like LEGO circuits/design goals).

Unclear mechanism:

- Could come from massive post-training in broad RL environments.
- Could emerge mostly from scale.
- Could require a new architecture with stronger generalization.

But directionally, it seems likely that "generalist model can do LEGO" becomes standard.

## Project Dates

- Oldest source image in this project: **February 1, 2025** (`artifacts/lego_instructions.png`)
- Original code attempt date: **February 2, 2025** (`src/main.py`)
- This retrospective and updated segmentation pass: **March 2, 2026**

## Untitled2

![Untitled2](./Untitled2.png)
