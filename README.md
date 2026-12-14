# Meter Memory

[Interactive workbench](https://harsh23kashyap.github.io/meter-memory/)

A finite binary-battery study following David Varodayan and Ashish Khisti, *Smart Meter Privacy Using a Rechargeable Battery: Minimizing the Rate of Information Leakage*, ICASSP 2011, DOI 10.1109/ICASSP.2011.5946886. [Author-hosted paper](https://www.comm.utoronto.ca/~akhisti/sm.pdf).

## Run

Python 3.12+ standard library only. `python verify_release.py` checks frozen hashes, recomputes all 120 models into a temporary directory, compares exact results and verifies deterministic delay identities and the website projection. `python -m http.server 8000 --directory site` serves the application. No account or telemetry is used. Review notes stay in browser storage; exports are local files.

## Finding

For eight independent binary load steps, always switching produces zero contemporaneous information while revealing seven input bits through delay. Fair stochastic charging and final-step charging choices show different privacy/terminal-charge tradeoffs. These are exact finite-model calculations, not real-household evidence, asymptotic rates or a deployable controller. See FINDINGS.md and PROTOCOL.md for assumptions and limitations.

The paper already identifies delayed leakage and discusses charging deadlines and Markov extensions. This application makes a bounded instance inspectable. No new algorithm or physical privacy protection is claimed. The original PDF is not redistributed or relicensed.

## Verification limits

Native desktop/phone controls, receipt download and saved-note persistence were checked. Spoken screen reader, OS-level reduced-motion behavior, exhaustive contrast and a user study have not been completed. CSS honors reduced motion; animation is finite and user-initiated. Performance scores are not claimed without a successful measured report.
