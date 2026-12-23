# Limitations

## Not proved

- **The value of `P*`.** We prove `21 < P* < 29` and `P* < 28.834`. The number 28.8338 is where square waves first succeed. Whether another signal succeeds earlier is open. Finite searches found none, which proves nothing.
- **The case `P = P*`.**
- **An explicit short-block cutoff `ℓ₀(P)`.** Theorem B says that one exists. It may shrink to zero near `P*`.
- **The undecided couplings at `ℓ = 0.2`**, for example `P = 35`. No defeating order of period up to 14 was found. That is a search result.
- **Uniqueness for `N > 30` by the same argument.** The inequality behind it fails above `N = 33.6`. Theorem B does not need it there.

## Hypotheses that cannot be dropped silently

- **Equal start.** Spin and memory must coincide at time zero. A tilt of 0.5 radians in the memory can reverse a 60/40 lead.
- **Fixed lead.** The initial lead must not shrink with the amplitude. A lead comparable to the amplitude can change sign inside one block.
- **Weak pulses.** The amplitudes covered by explicit bounds are tiny, about `1.2·10⁻⁵` for `P = ℓ = 1` and a 60/40 start. The numerical runs use amplitudes from 0.0025 to 0.08. They agree with the leading-order law but are not covered by those bounds.
- **Exact balance.** Each block must sum to exactly zero. Fields that vanish only on average are not treated.
- **The model.** One spin, one memory time, an exactly exponential memory, no noise, no anisotropy. Whether any material realizes the relevant couplings is not discussed.

## Not checked

- **No human review.** To our knowledge no mathematician has refereed the proofs, and there has been no journal review.
- **Limited independence.** The proofs, the criticism and the audit come from AI systems. The audit had seen the theorem statements before it began, so it was not blind. Agreement between such systems is weaker evidence than independent human verification.
- **Literature.** A separate AI session made a documented search of 223 queries up to 23 December 2026. It found no equivalent result, which does not prove that none exists. Its keyword search of arXiv was mostly blocked by rate limits. We ran 20 further arXiv queries on 23 December 2026 and found nothing equivalent. Google Scholar was not used. McMillan (1955), Leggett and Garg (1985) and Miyazaki and Seki (1998) are cited from bibliographic records, abstracts and later papers. Their full texts were not read. The three-time inequality is cited from a later review.
- **Computation.** The interval arithmetic trusts Arb and `python-flint`. It has not been repeated with a second library.
