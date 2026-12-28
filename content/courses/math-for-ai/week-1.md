---
title: Week one
dek: A 3.5 hour self-lecture on what a model is as a mathematical object.
kicker: Math for AI
kind: week
date: 27 Dec 2026
---

## The week's question

What mathematical objects is a modern AI model made of, and which questions sit under training, generalization, and decision making?

## What this week covers

A model, in the first lecture, is a parameterized function. Inputs become vectors. Parameters are arrays of numbers. Training changes those numbers to reduce a loss. Prediction is evaluation of the function. Decision making adds a further question: which action should follow from the prediction, and under what uncertainty.

The week stays with three families:

- Linear algebra: vectors, matrices, and why representations live in spaces.
- Probability: a model often returns a distribution, not a single fact.
- Optimization: learning is a search over parameters, guided by a gradient.

Generalization is named, not solved. A low training loss is not the same as a true claim about new cases.

## Timed lecture

- 20 min: before-note. Write what a model, a loss, and a probability currently mean.
- 60 min: vectors, matrices, and linear maps. Use Mathematics for Machine Learning, chapters 2 and 3, as the anchor.
- 50 min: probability and expectation. Chapter 6 of the same book.
- 40 min: gradients and the idea of continuous optimization. Chapter 7.
- 20 min: connect the three families to one learning system: input, representation, loss, update.
- 20 min: lecture back in writing.

## What must be understood to give the lecture

- A vector is not just a list; it is a point in a space where distance and direction matter.
- A probabilistic model states uncertainty, not only a guess.
- A gradient says how the loss changes if a parameter moves a little.
- Training, generalization, and decision making are different questions.

## Readings

- [Mathematics for Machine Learning](https://mml-book.com), chapters 2, 3, 6, and 7.

## Self-lecture prompts

1. What is a representation, in mathematical language?
2. Why does a classifier often output probabilities?
3. What does a gradient descent step actually change?
4. Why can a model fit the training data and still fail?

## Written check

Write one page that defines model, loss, gradient, and generalization, then says how they meet in one training step. File it in [Notes](/notes/).
