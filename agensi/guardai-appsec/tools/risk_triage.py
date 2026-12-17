"""Qualitative, local-only risk triage helper for GuardAI AppSec.

This tool does not scan, exploit, connect to networks, or read project files.
Use non-sensitive assessment inputs only.
"""
from __future__ import annotations

import argparse
import json
from typing import Literal

Level = Literal["baixo", "medio", "alto"]
IMPACT = {"baixo": 1, "medio": 2, "alto": 3}
PROBABILITY = {"baixa": 1, "media": 2, "alta": 3}


def classify_risk(impact: str, probability: str) -> dict[str, str]:
    """Return a qualitative triage label and transparent rationale."""
    if impact not in IMPACT:
        raise ValueError("impact must be one of: baixo, medio, alto")
    if probability not in PROBABILITY:
        raise ValueError("probability must be one of: baixa, media, alta")

    score = IMPACT[impact] * PROBABILITY[probability]
    if score <= 2:
        severity = "baixa"
    elif score <= 4:
        severity = "media"
    elif score <= 6:
        severity = "alta"
    else:
        severity = "critica"

    return {
        "impact": impact,
        "probability": probability,
        "triage_score": str(score),
        "severity": severity,
        "note": (
            "Classificação qualitativa auxiliar; não é CVSS, certificação "
            "ou substituto de avaliação especializada."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organiza uma triagem qualitativa local de risco."
    )
    parser.add_argument("--impact", choices=IMPACT, required=True)
    parser.add_argument("--probability", choices=PROBABILITY, required=True)
    args = parser.parse_args()
    print(json.dumps(classify_risk(args.impact, args.probability), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
