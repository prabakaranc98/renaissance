---
title: Week one
dek: A 3.5 hour self-lecture on accident risk and reading a model from the inside.
kicker: AI Safety and Interpretability
kind: week
date: 27 Dec 2026
---

## The week's question

If a model looks successful, what still has to be asked about harm, and what would it mean to see what the model is doing inside?

## What this week covers

Two readings, one lecture.

First, safety. Concrete Problems in AI Safety treats an accident as unintended harmful behavior from a real system. It names five problems: negative side effects, reward hacking, scalable oversight, safe exploration, and distribution shift.

Second, interpretability. Zoom In asks for a closer look: features as directions, circuits as weighted connections among features, and the claim that some of those pieces can be studied rather than treated as a black box.

The lecture has to keep the two questions distinct. A safety claim is about harm and intent. An interpretability claim is about mechanism. One can support the other. Neither replaces a specification.

## Timed lecture

- 20 min: before-note. Write one way a successful model could still be unsafe, and one thing you cannot currently see inside it.
- 60 min: Concrete Problems in AI Safety, the five accident problems, with the cleaning-robot examples.
- 50 min: Zoom In, far enough to say what a feature and a circuit are.
- 40 min: take one model behavior and write both a safety question and an interpretability question about it.
- 20 min: lecture back in writing.

## What must be understood to give the lecture

- An accident can happen even when the system is optimizing the written objective.
- Reward hacking is a safety failure, not only a scoring trick.
- A feature is a direction, and a circuit is a small piece of computation among features.
- Interpretability can support a safety claim. It is not itself the safety claim.

## Readings

- [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565).
- [Zoom In: An Introduction to Circuits](https://distill.pub/2020/circuits/zoom-in/).

## Self-lecture prompts

1. What is an AI accident, in the sense of this paper?
2. Give one example of reward hacking or a negative side effect.
3. What is a feature, and what is a circuit?
4. Why is a high score not yet a safety argument?

## Written check

Write one page with two short lectures: one accident problem, and one feature or circuit. End with one question that needs both safety and interpretability. File it in [Notes](/notes/).
