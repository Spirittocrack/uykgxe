# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Host-owned Alpha experiment authority and deterministic execution."""

from .contracts import (
    AlphaDevelopmentFitEvidence,
    AlphaExperimentBatch,
    AlphaExperimentBatchResult,
    AlphaExperimentCandidateResult,
    AlphaResearchProgram,
)
from .mandate import (
    AlphaModelRecipeProposal,
    AlphaResearchModelMandate,
    AlphaResearchModelRecipe,
    build_current_alpha_research_model_mandate,
)

__all__ = [
    "AlphaDevelopmentFitEvidence",
    "AlphaExperimentBatch",
    "AlphaExperimentBatchResult",
    "AlphaExperimentCandidateResult",
    "AlphaModelRecipeProposal",
    "AlphaResearchModelMandate",
    "AlphaResearchModelRecipe",
    "AlphaResearchProgram",
    "build_current_alpha_research_model_mandate",
]
