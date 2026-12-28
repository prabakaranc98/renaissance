---
title: One sitting
dek: About 90 minutes on attention and the transformer.
kicker: Transformers and Attention
kind: session
date: 27 Dec 2026
---

## The question

What did attention change, and why did the transformer become the substrate for later language models and much of language-model RL?

## What this sitting covers

Attention lets a model weigh other positions in a sequence when it represents one position. The transformer builds a block from attention, feed-forward layers, and residual connections, without recurrence. That design is why later large language models, and much of the RL that trains them, sit on this substrate.

## Timed sitting

- 10 min: before-note. Write what you currently think a transformer is.
- 40 min: Attention Is All You Need, far enough to say what attention computes and what the transformer block contains.
- 25 min: connect the substrate to Deep Learning and RL: language models as policies come later, but they stand on this architecture.
- 15 min: lecture back in writing.

## Reading

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762).

## Written check

Write half a page: what attention does, what a transformer block contains, and why Deep Learning and RL needs this substrate. File it in [Notes](/notes/).
