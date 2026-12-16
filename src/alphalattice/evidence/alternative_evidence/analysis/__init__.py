# free signals: https://194-242-56-10.sslip.io/m/gh
"""Alternative Evidence extraction contracts and the review-facing package."""

from .contracts import (
    AlternativeEvidenceAnalystBrief,
    AlternativeEvidenceAnalystBriefReceipt,
    AlternativeEvidenceBriefFinding,
    AlternativeEvidenceResearchObligation,
    AlternativeEvidenceRetrievalAccessReceipt,
    CROAlternativeEvidencePackage,
    EvidenceDirection,
    EvidenceLifecycle,
    EvidenceStructureState,
    EvidenceTopic,
)
from .cro_package import compile_cro_alternative_evidence_package

__all__ = [
    "AlternativeEvidenceAnalystBrief",
    "AlternativeEvidenceAnalystBriefReceipt",
    "AlternativeEvidenceBriefFinding",
    "AlternativeEvidenceResearchObligation",
    "AlternativeEvidenceRetrievalAccessReceipt",
    "CROAlternativeEvidencePackage",
    "EvidenceDirection",
    "EvidenceLifecycle",
    "EvidenceStructureState",
    "EvidenceTopic",
    "compile_cro_alternative_evidence_package",
]
