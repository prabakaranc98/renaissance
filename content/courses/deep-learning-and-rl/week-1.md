---
title: Week one
dek: Give a 3.5 hour self-lecture on why deep learning and reinforcement learning had to meet.
kicker: Deep Learning and RL
kind: week
date: 27 Dec 2026
---

## The week's question

Why was classical reinforcement learning not enough, and what changed when deep networks became the function approximator?

## Before-note

Spend 20 minutes writing what is already understood, without reading ahead. Name MDPs, reward, value, and deep learning in whatever words are currently available. Keep the note. The lecture is measured against it.

## What this week covers

### Sequential decision making

An agent observes a state, chooses an action, receives a reward, and moves on. The aim is not one good action. It is a high expected return over time. Sutton and Barto frame this as the reinforcement learning problem: learning from interaction to achieve a goal.

Three ideas have to be lecture-ready:

- Return: the sum of future rewards, usually discounted.
- Value: how good a state or action is, measured by expected return.
- Credit assignment: which earlier actions deserve credit or blame for a later reward.

Exploration sits beside these. A learner that only repeats what already looks good never finds the better path.

### Why deep learning changed the attempt

Classical methods work when the state can be stored in a table, or described by a few hand-made features. Pixels, language, and long histories do not fit in a table. Deep networks made it possible to learn a representation and a value or policy together.

The 2013 Atari paper is the clean historical marker. Mnih and colleagues trained a convolutional network with a variant of Q-learning, from raw pixels, reward, and terminal signals. The paper is explicit about the difficulties: delayed reward, correlated samples, and a data distribution that changes as the policy changes.

### The first meetings, as a map

Hold this as a map, not a recipe list.

- Deep Q-learning showed that a network could play from pixels.
- Policy-gradient methods, later including PPO, became the practical way to improve a stochastic policy.
- Transformers later became the substrate for language models. Attention Is All You Need is the architecture paper, not an RL paper, and that distinction matters.
- InstructGPT used human feedback and reinforcement learning to make a language model follow instructions.
- DeepSeek-R1 later showed that reasoning behavior can be incentivized by reinforcement learning on verifiable tasks.

Week one does not require mastery of PPO, RLHF, or R1. It requires the ability to say why each step became necessary.

## Timed lecture

- 20 min: the question, and the before-note.
- 50 min: return, value, credit assignment, exploration. Use Sutton and Barto, chapter 1, as the anchor.
- 50 min: why tables and hand-made features fail on pixels and language. Read the Atari paper closely enough to explain replay and the non-stationary data problem.
- 40 min: draw the map from DQN to transformers to InstructGPT to R1. One sentence per step: what problem forced it.
- 30 min: read one primary source without skimming. Prefer the Atari paper if the history is still thin; prefer InstructGPT if the classical frame is already solid.
- 20 min: give the lecture back in writing, without looking.

## What must be understood to give the lecture

- The difference between predicting a label and choosing actions over time.
- Why delayed reward makes credit assignment hard.
- Why a table of states fails when the input is an image or a long text.
- Why a 2026 reasoning model is still, in part, an RL story.

## Readings

- [Sutton and Barto, Reinforcement Learning: An Introduction](http://incompleteideas.net/book/the-book-2nd.html), chapter 1.
- [Playing Atari with Deep Reinforcement Learning](https://arxiv.org/abs/1312.5602).
- Optional map readings, not required for the first lecture: [Attention Is All You Need](https://arxiv.org/abs/1706.03762), [InstructGPT](https://arxiv.org/abs/2203.02155), [DeepSeek-R1](https://arxiv.org/abs/2501.12948).

## Self-lecture prompts

1. Explain return and value to someone who knows supervised learning and nothing else.
2. Why is credit assignment harder than classification error?
3. What did the Atari paper have to solve that a supervised vision model did not?
4. Why is a transformer paper on the map of an RL course?
5. What changed when the policy became a language model?

## Written check

Without looking, write one page:

- the week's question
- the four classical ideas
- the deep-learning shift
- the five-step map
- one remaining confusion

If the page cannot be written, the week is not finished. File the note in [Notes](/notes/).
