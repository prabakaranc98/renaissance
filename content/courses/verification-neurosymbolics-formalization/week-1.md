---
title: Week one
dek: A 3.5 hour self-lecture on scores, specifications, and where symbols enter.
kicker: Verification, Neurosymbolics, and Formalization
kind: week
date: 27 Dec 2026
---

## The week's question

What has to be true before one can say that an AI system did what it was supposed to do, and where would a symbolic rule help make that claim precise?

## What this week covers

A score on a benchmark is evidence of one kind. It is not yet a specification, and it is not yet a proof. Week one separates four layers:

- Intent: what a person meant the system to do.
- Specification: a written statement of the required behavior.
- Check: a test, evaluation, monitor, or proof aimed at that statement.
- Failure: the ways a system can satisfy the check and still miss the intent.

Lamport's Specifying Systems is the formal anchor: a specification is a written description of what a system is supposed to do. Neurosymbolic AI is the later join: learned models with symbolic knowledge and reasoning. Week one only needs the distinction. A network can predict. A symbol can state a constraint. Verification asks whether the combined system met the claim.

## Timed lecture

- 20 min: before-note. Write one claim about a model you have used, and what would convince you it is true.
- 50 min: intent versus specification versus check. Read the opening of Specifying Systems, Part I, far enough to say what a specification is.
- 40 min: Neurosymbolic AI: The 3rd Wave, far enough to say what neurosymbolics is trying to join.
- 40 min: take one AI claim, such as "the model follows instructions," and split it into intent, specification, check, likely failure, and one symbolic constraint.
- 30 min: write the lecture back, including one claim that a benchmark cannot settle.

## What must be understood to give the lecture

- A high score is not the same as a satisfied specification.
- Formalization is useful even when a full proof is out of reach, because it forces the claim into the open.
- Neurosymbolics is the attempt to keep learned perception and symbolic constraint in one system.
- A symbolic rule helps only if the claim it states is the claim that was meant.

## Readings

- [Specifying Systems](https://www.lamport.org/tla/book.html), the idea of a specification and the start of Part I.
- [Neurosymbolic AI: The 3rd Wave](https://arxiv.org/abs/2012.05876).

## Self-lecture prompts

1. What is the difference between intent, specification, and check?
2. Why can a system pass tests and still be wrong in use?
3. What does neurosymbolics try to join?
4. What would a specification for an instruction-following model have to say?

## Written check

Write one AI claim in three lines: the intent, the specification, and the check. Then write one symbolic constraint that would make the claim sharper. File it in [Notes](/notes/).
