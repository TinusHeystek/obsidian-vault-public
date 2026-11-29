---
title: Systematic debugging
aliases: [evidence-first-debugging, reproducible-diagnosis]
tags: [software-engineering, debugging, verification]
visibility: public
publish: true
---

# Systematic debugging

## Core idea

Establish an observable failure before choosing an explanation. A useful debugging
loop runs the actual failing path, distinguishes the reported symptom from nearby
failures, and can detect whether a proposed fix helped.

## Evidence and limits

[[Sources/Skills/Matt Pocock/diagnosing-bugs]] specifies reproduction, minimization,
ranked falsifiable hypotheses, targeted instrumentation, regression protection,
and cleanup. Its [pinned process](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/diagnosing-bugs/SKILL.md)
requires an already-exercised symptom-detecting command before hypotheses.
For intermittent failures it seeks a higher reproduction rate rather than
claiming every run will fail. Performance investigation starts with a baseline.

These are useful constraints on speculation, not proof that every fault can
be reproduced locally or that a fast loop guarantees the right root cause.
The source's categorical and numerical confidence claims are prescriptions,
not experimental results. Access restrictions can legitimately stop diagnosis.

## Practical implications

- Reduce a failing case one factor at a time; retain the original scenario
  for final verification.
- Compare several explanations by predictions that could prove them wrong.
- Put regression tests where they reproduce the real multi-caller or integration
  pattern. A convenient shallow test can miss the actual bug.
- Treat a missing test seam as architectural information rather than inventing
  a reassuring but ineffective regression case.
- Redact captured traces and commands. The
  [human-loop template](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/diagnosing-bugs/scripts/hitl-loop.template.sh)
  echoes observations, so it is not a credential-entry channel.

## Connections

[[Concepts/Software Engineering/Behavioral testing]] ·
[[Concepts/Software Engineering/Deep modules]] ·
[[Concepts/Software Engineering/Agent feedback loops]] ·
[[Concepts/Software Engineering/Issue triage]]
