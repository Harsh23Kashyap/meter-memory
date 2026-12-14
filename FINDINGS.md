# What a snapshot misses

Exact authored finite-horizon calculation based on Varodayan and Khisti (ICASSP 2011). No household measurements, physical battery or new asymptotic-rate claim.

At horizon 8 with independent equiprobable inputs, always switching the battery produces zero average contemporaneous mutual information but 0.875 sequence bits per step: the meter reveals the first seven of eight input bits through a one-step delay. This explanatory reproduction illustrates the memory issue already described by the authors.

The fair stochastic policy has 0.46517024 sequence bits/step and terminal-full probability 0.498046875. Reserving the final feasible choice for charging raises terminal-full probability to 0.748046875 while sequence leakage rises to 0.50369011 bits/step. Finishing full is not guaranteed: an empty battery cannot charge when the final input consumes the available unit. This is a concrete finite-horizon application of a constraint discussed in the paper, not a newly invented research direction or a universally improved policy.

All 120 policy/persistence/horizon settings are retained. The biased-load and million-step asymptotic figures from the paper were not reproduced. The source's reported 26% reduction is not our measured result. Horizon effects, initial empty charge and initial previous output zero matter. No stochastic uncertainty interval is needed for exact finite enumeration; model uncertainty and external validity remain substantial.

Validation: exhaustive feasible-path enumeration, conditional forward probability recursion for every binary input/output pair, direct mutual-information sum versus the entropy identity, total probability and energy balance. The forward checker shares the policy transition function and is not an independent policy specification. Fresh output is byte-identical. A separate deterministic delay/no-storage identity check is included in the release verifier.
