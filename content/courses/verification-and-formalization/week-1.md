---
title: Week one
dek: A 3.5 hour self-lecture on the difference between a score and a verified claim.
kicker: Verification and Formalization
kind: week
date: 27 Dec 2026
---

## The week's question

What has to be true before one can say that an AI system did what it was supposed to do?

## What this week covers

A score on a benchmark is evidence of one kind. It is not yet a specification, and it is not yet a proof. Week one separates four layers:

- Intent: what a person meant the system to do.
- Specification: a written statement of the required behavior.
- Check: a test, evaluation, monitor, or proof aimed at that statement.
- Failure: the ways a system can satisfy the check and still miss the intent.

Concrete Problems in AI Safety is the AI anchor. It names wrong objectives, reward hacking, scalable oversight, unsafe exploration, and distribution shift. Lamport's Specifying Systems is the formal anchor: a specification is a written description of what a system is supposed to do.

## Timed lecture

- 20 min: before-note. Write one claim about a model you have used, and what would convince you it is true.
- 50 min: intent versus specification versus check. Read the opening of Specifying Systems, Part I, far enough to say what a specification is.
- 50 min: Concrete Problems in AI Safety, the five accident problems.
- 40 min: take one AI claim, such as "the model follows instructions," and split it into intent, specification, check, and likely failure.
- 30 min: write the lecture back, including one claim that a benchmark cannot settle.

## What must be understood to give the lecture

- A high score is not the same as a satisfied specification.
- Reward hacking is what happens when the check is easier to game than the intent is to meet.
- Formalization is useful even when a full proof is out of reach, because it forces the claim into the open.

## Readings

- [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565).
- [Specifying Systems](https://www.lamport.org/tla/book.html), the idea of a specification and the start of Part I.

## Self-lecture prompts

1. What is the difference between intent, specification, and check?
2. Give an example of reward hacking in ordinary language.
3. Why can a system pass tests and still be wrong in use?
4. What would a specification for an instruction-following model have to say?

## Written check

Write one AI claim in three lines: the intent, the specification, and the check. Then write the failure the check would miss. File it in [Notes](/notes/).
