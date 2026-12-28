---
title: Week one
dek: A 3.5 hour self-lecture on one training step and why systems choices change a claim.
kicker: Systems for AI
kind: week
date: 27 Dec 2026
---

## The week's question

What actually happens in one training step, and why can two runs of the "same" method be different experiments?

## What this week covers

A training step is not only a gradient. Data must be loaded. Activations and parameters must sit in memory. The device must move tensors between slower and faster memory. The update must be written back. If the sequence is long, attention can become a memory problem before it is an arithmetic problem.

FlashAttention is the week-one systems paper because it makes that point cleanly: exact attention can be faster when the algorithm is written around GPU memory movement, not only around FLOPs.

The lecture should also name the path after training: a served model has latency, batching, and cost. A reported quality number without the budget is incomplete.

## Timed lecture

- 20 min: before-note. Write the current picture of how a model is trained and served.
- 50 min: draw one training step: data, forward pass, loss, backward pass, update, memory.
- 50 min: read FlashAttention closely enough to explain HBM, SRAM, and why IO matters.
- 40 min: list the systems facts that can change an experimental claim: batch size, sequence length, precision, hardware, and inference budget.
- 30 min: lecture back in writing.

## What must be understood to give the lecture

- Training is a pipeline, not a single equation.
- Memory hierarchy can dominate runtime.
- A quality claim needs the systems budget that produced it.

## Readings

- [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135).

## Self-lecture prompts

1. Name the stages of one training step.
2. Why can attention be limited by memory movement?
3. What systems facts should accompany a reported model score?
4. How does serving differ from training?

## Written check

Draw one training step and one serving request. Under each, write the resource that can become the bottleneck. File the note in [Notes](/notes/).
