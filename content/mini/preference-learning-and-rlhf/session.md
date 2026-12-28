---
title: One sitting
dek: About 90 minutes on preference learning and RLHF.
kicker: Preference Learning and RLHF
kind: session
date: 27 Dec 2026
---

## The question

How does a language model learn from human preference, and what does that training still leave unchecked?

## What this sitting covers

InstructGPT trains a model to follow instructions with human feedback. People compare outputs. A reward model learns those preferences. RL then updates the language model against that reward. The method can make a model more helpful. It does not by itself specify the intent, prove the behavior, or show that the preference was the right target.

## Timed sitting

- 10 min: before-note. Write what you currently think RLHF is.
- 45 min: the InstructGPT paper, far enough to say the three stages: supervised fine-tuning, reward model, RL.
- 20 min: what preference learning does not settle, for safety and for verification.
- 15 min: lecture back in writing.

## Reading

- [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155).

## Written check

Write half a page: the three stages of RLHF, and one claim that preference training cannot settle. File it in [Notes](/notes/).
