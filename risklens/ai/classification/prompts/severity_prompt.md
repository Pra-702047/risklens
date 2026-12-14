# Severity Prompt (reference only)

Severity is computed by the deterministic weighted formula in
severity_scoring/scorer.py, NOT by a separate LLM call -- explainability
and consistency matter more here than marginal accuracy from an LLM guess.
This file documents the emergency-keyword list used as one input signal.

Emergency keywords (Hindi/Marathi/English): accident, fire, blood,
unconscious, "person hit", aag, khoon, dhakka lagi.
