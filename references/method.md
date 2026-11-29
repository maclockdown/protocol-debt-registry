# Method: six-stage funnel and counting rules

Each stage filters before the next one spends effort. Record the cost and the discards of every stage. Each stage has an effort cap; an attempt that makes no progress inside the cap is recorded as inconclusive.

| # | Stage | Question | Output | Filter |
| --- | --- | --- | --- | --- |
| 1 | Scope | Which external inputs reach the service, and through what channel? | Targets reachable from outside | Only what is reachable with few privileges |
| 2 | Registry | Which assumption supports each input-to-operation step, and who verifies it? | Registry entries with an owner | Discard assumptions already proven |
| 3 | Prediction | Which sibling paths lack the guard a fixed path already has? | Dated, frozen predictions | Class criterion fixed in advance |
| 4 | Validation | Does the oracle of its class confirm the gap? | A validated finding with evidence | Discard false positives before spending more |
| 5 | Real reach | What authority does the input obtain? | Position on the evidence ladder | Separate presence from reach |
| 6 | Review | Does the cause match the predicted one, and is it unique? | A finding counted by root cause | Independent review of the process |

## Rules

1. **Level per claim.** Every claim is A, B or C and is never presented with the confidence of a higher level.
2. **Hit by mechanism.** A prediction counts only if the later finding opens the same guard gap.
3. **A real defect is not a vulnerability.** Classify hardening as hardening.
4. **Discard as rigorously as you find.** Test with only what the attacker really controls.
5. **No edited versions.** Version hypotheses, freeze the cut, hold the reserved set until the verdict; a seen cut does not confirm a hypothesis changed afterwards.
6. **Count by root cause** and re-validate against current code before counting.
7. **Fix the model and harness.** If an LLM acts as analyst, record its version, repeat on each model generation, and do not use it on historical cases it knows from training.

## Metrics

Coverage, false-positive rate, cost per confirmed hit, and registry balance (the share of critical assumptions with an owner, a test and a current review date). Count of assumptions found is not a success metric: it rewards noise.
