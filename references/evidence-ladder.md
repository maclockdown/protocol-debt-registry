# Evidence ladder and levels

## Ladder (four rungs, no skipping)

| Rung | Meaning | Typical evidence |
| --- | --- | --- |
| present | The component exists in the service. | SBOM, config, source |
| reachable | An external input can reach it. | Routing, exposure, call path |
| attempt_observed | There is a trace that someone tried it. | Real telemetry only; not applicable to code-reading cases |
| demonstrated | The oracle of its class confirms the gap. | Reproduction with only what the attacker controls |

A presence is not a reach, and a reach is not a compromise. Rank the registry by rung first.

## Levels (per claim)

- **A:** primary source or your own reproduction.
- **B:** secondary source or an explicit inference.
- **C:** hypothesis or unverified data.

## Oracles by class

| Class | Oracle | Minimum evidence |
| --- | --- | --- |
| Memory | Observable corruption (sanitizer) | Reproducible trace |
| Authority | A tracked value from input to a privileged operation, reproduced with only what the attacker controls | The value reaches the operation with the service's permissions |
| Contract | Test of the documented guarantee in the new context | The guarantee fails on a valid input |
| Lifecycle | Use of state after another layer released it | Access to state whose owner is released |

## Wording

A hardening finding is classified as hardening. An inconclusive attempt is recorded as inconclusive, not as negative. A design observation is not a vulnerability.
