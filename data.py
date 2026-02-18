"""Business logic for AI Case Analyzer"""

from dataclasses import dataclass


@dataclass
class Case:
    """Data model for a case"""
    case_id: str
    score: float
    required_score: float
    version: str
    llm_response: str
    llm_reason: str
    llm_prompt: str
    status: str


class DataManager:
    """Manages case data"""

    @staticmethod
    def get_sample_data():
        """Generate sample case data"""
        return [
            Case("CASE_001", 0.94, 0.85, "v1.2",
                 "The analysis indicates strong alignment with requirements.",
                 "High confidence score with minimal deviation.",
                 "Evaluate the model output against the provided rubric...",
                 "pass"),
            Case("CASE_002", 0.76, 0.85, "v1.1",
                 "Model output partially meets expectations.",
                 "Score below threshold due to incomplete coverage.",
                 "Analyze completeness of the response...",
                 "fail"),
            Case("CASE_003", 0.88, 0.85, "v1.2",
                 "Output demonstrates good understanding.",
                 "Meets requirements with minor improvements needed.",
                 "Check consistency across all sections...",
                 "pass"),
            Case("CASE_004", 0.81, 0.85, "v1.0",
                 "Marginally acceptable performance detected.",
                 "Close to threshold; needs refinement.",
                 "Verify edge cases handling...",
                 "fail"),
            Case("CASE_005", 0.92, 0.85, "v1.3",
                 "Excellent alignment with all criteria.",
                 "Exceeds baseline requirements significantly.",
                 "Validate output quality metrics...",
                 "pass"),
        ]

    @staticmethod
    def get_ai_commentary():
        """Get AI commentary"""
        return {
            "Model Performance":
                "The LLM demonstrates consistent accuracy across varied input distributions. "
                "Particular strength in semantic understanding with 94% alignment to gold standards. "
                "Areas for improvement: edge case handling and response diversity.",

            "Version Stability":
                "v1.3 shows marked improvements over v1.0, particularly in constraint adherence. "
                "Migration from v1.1 to v1.2 introduced enhanced context preservation. "
                "Recommend continued incremental versioning strategy.",

            "Score Distribution":
                "Mean performance: 0.862 across all cases. "
                "Standard deviation indicates stable performance (σ=0.067). "
                "No significant outliers; distribution suggests robust model generalization.",

            "Failure Analysis":
                "2 cases below threshold (40% pass rate). "
                "Common pattern: incomplete coverage in edge cases. "
                "Recommendation: augment training data with boundary conditions.",
        }


class CaseManager:
    """Case utilities"""

    @staticmethod
    def filter_cases(cases, status_filter):
        """Filter cases by status"""
        if status_filter == "All":
            return cases
        return [c for c in cases if c.status.lower() == status_filter.lower()]

    @staticmethod
    def get_status_color(status):
        """Get CSS class for status"""
        return "case-id-pass" if status == "pass" else "case-id-fail"

    @staticmethod
    def validate_index(current_index, filtered_count):
        """Validate index"""
        if current_index >= filtered_count:
            return max(0, filtered_count - 1)
        return current_index