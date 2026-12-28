---
title: Systems for AI
dek: Compute, memory, training, serving, and the cost of a real run.
kicker: Course 4
kind: course
date: 27 Dec 2026
---

This course is about the machines and software that make AI possible. A method that works in a notebook can fail when memory, bandwidth, batching, or serving cost become the real constraint.

## Why this course belongs here

Deep learning and RL now happen at a scale where systems choices change the scientific claim. A longer context, a larger batch, or a faster attention kernel can decide whether an experiment is even runnable. Evaluation also depends on systems: latency, throughput, and the budget under which a model was measured.

## Arc

1. The path of one training step: data, compute, memory, update.
2. Why memory movement often matters more than peak FLOPs.
3. Parallel training and the cost of communication.
4. Inference and serving.
5. Measurement: what a systems claim has to report.

## Week one

[Week one](/courses/systems-for-ai/week-1/) follows one training step from data to update, and asks why systems choices change what an experiment can claim.

## Connections

- Deep Learning and RL supplies the workloads.
- Math for AI helps read complexity and memory arguments.
- Verification asks whether a speedup preserved the model's behavior.
- Swarms, Mechanism Design, and Emergence appears later, when many agents or users share a system.
- AI Safety and Interpretability needs systems that can actually run an oversight or interpretability check.
