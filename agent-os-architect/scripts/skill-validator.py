#!/usr/bin/env python3
"""
SKILL VALIDATOR v2.0
Comprehensive Quality Gate System

Purpose:
  - Validate SKILL.md files against 40+ criteria
  - Generate quality scores (0-100)
  - Identify gaps and improvements
  - Certify production readiness

Quality Checklist Categories:
  1. Completeness (8 checks)
  2. Clarity (5 checks)
  3. Safety (7 checks)
  4. Functionality (6 checks)
  5. Testability (5 checks)

Usage:
  python skill-validator.py path/to/SKILL.md --strict

Exit codes:
  0 = Production ready (≥85)
  1 = Good (80-84)
  2 = Acceptable (70-79)
  3 = Draft (60-69)
  4 = Incomplete (<60)
"""

import re
import json
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, field
from enum import Enum
import sys


class QualityLevel(Enum):
    PRODUCTION_READY = 90
    GOOD = 80
    ACCEPTABLE = 70
    DRAFT = 60
    INCOMPLETE = 0


@dataclass
class ValidationCheck:
    category: str
    name: str
    passed: bool
    severity: str  # "critical", "high", "medium", "low"
    message: str
    suggestion: Optional[str] = None


@dataclass
class ValidationResult:
    skill_name: str
    version: str
    overall_score: float
    quality_level: str
    checks_passed: int
    total_checks: int
    categories: Dict[str, float] = field(default_factory=dict)
    passed_checks: List[ValidationCheck] = field(default_factory=list)
    failed_checks: List[ValidationCheck] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)


class SkillParser:
    """Parse SKILL.md file"""
    
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.content = self._read_file()
        self.sections = self._extract_sections()
    
    def _read_file(self) -> str:
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"❌ Cannot read file: {e}")
            sys.exit(4)
    
    def _extract_sections(self) -> Dict[str, str]:
        """Extract major sections from SKILL.md"""
        sections = {}
        
        # Extract everything between headers
        pattern = r'^## (.+?)\n(.*?)(?=^## |\Z)'
        matches = re.finditer(pattern, self.content, re.MULTILINE | re.DOTALL)
        
        for match in matches:
            header = match.group(1).strip()
            body = match.group(2).strip()
            sections[header] = body
        
        return sections
    
    def has_section(self, section_name: str) -> bool:
        """Check if section exists"""
        return any(s.lower().startswith(section_name.lower()) for s in self.sections.keys())
    
    def get_section(self, section_name: str) -> Optional[str]:
        """Get section content"""
        for key, value in self.sections.items():
            if key.lower().startswith(section_name.lower()):
                return value
        return None
    
    def count_lines_in_section(self, section_name: str) -> int:
        """Count lines in a section"""
        section = self.get_section(section_name)
        if section:
            return len(section.split('\n'))
        return 0
    
    def count_items_in_section(self, section_name: str) -> int:
        """Count bullet/numbered items in section"""
        section = self.get_section(section_name)
        if not section:
            return 0
        
        # Count lines starting with - or *
        items = [line for line in section.split('\n') if line.strip().startswith(('-', '*', '1.', '2.'))]
        return len(items)


class CompletenessValidator:
    """Validate completeness (8 checks)"""
    
    def validate(self, parser: SkillParser) -> List[ValidationCheck]:
        checks = []
        
        # Check 1: Role defined
        checks.append(ValidationCheck(
            category="Completeness",
            name="Role Definition",
            passed=parser.has_section("role") and len(parser.get_section("role") or "") > 50,
            severity="critical",
            message="Skill role should be clearly defined" if not parser.has_section("role") else "",
            suggestion="Add '## Role' section with at least 50 characters describing the skill's expertise"
        ))
        
        # Check 2: Primary goal
        checks.append(ValidationCheck(
            category="Completeness",
            name="Primary Goal",
            passed=parser.has_section("goal") and len(parser.get_section("goal") or "") > 30,
            severity="critical",
            message="Primary goal must be defined",
            suggestion="Add '## Primary Goal' section with clear objective"
        ))
        
        # Check 3: Inputs specified
        checks.append(ValidationCheck(
            category="Completeness",
            name="Input Specification",
            passed=parser.has_section("input"),
            severity="high",
            message="Input format not specified",
            suggestion="Add '## Inputs' section with type, format, and schema"
        ))
        
        # Check 4: Outputs specified
        checks.append(ValidationCheck(
            category="Completeness",
            name="Output Specification",
            passed=parser.has_section("output"),
            severity="high",
            message="Output format not specified",
            suggestion="Add '## Outputs' section with expected format and schema"
        ))
        
        # Check 5: Success metrics defined
        metrics_count = parser.count_items_in_section("success metrics")
        checks.append(ValidationCheck(
            category="Completeness",
            name="Success Metrics",
            passed=metrics_count >= 3,
            severity="high",
            message=f"Only {metrics_count} success metrics (need ≥3)",
            suggestion="Add at least 3 measurable success criteria"
        ))
        
        # Check 6: Tools listed
        tools_count = parser.count_items_in_section("tools")
        checks.append(ValidationCheck(
            category="Completeness",
            name="Tools Definition",
            passed=tools_count >= 1,
            severity="medium",
            message=f"Only {tools_count} tools defined",
            suggestion="Add at least 1 tool/capability this skill uses"
        ))
        
        # Check 7: Error handling
        checks.append(ValidationCheck(
            category="Completeness",
            name="Error Handling",
            passed=parser.has_section("error"),
            severity="high",
            message="Error handling not documented",
            suggestion="Add '## Error Handling' section with recovery procedures"
        ))
        
        # Check 8: Examples provided
        examples_count = parser.count_items_in_section("example")
        checks.append(ValidationCheck(
            category="Completeness",
            name="Examples",
            passed=examples_count >= 3,
            severity="medium",
            message=f"Only {examples_count} examples (recommend ≥3)",
            suggestion="Add at least 3 worked examples"
        ))
        
        return checks


class ClarityValidator:
    """Validate clarity (5 checks)"""
    
    def validate(self, parser: SkillParser) -> List[ValidationCheck]:
        checks = []
        content = parser.content.lower()
        
        # Check 1: No ambiguous pronouns
        ambiguous_pronouns = [' it ', ' they ', ' them ', ' this ']
        has_ambiguous = any(content.count(p) > 10 for p in ambiguous_pronouns)
        checks.append(ValidationCheck(
            category="Clarity",
            name="Pronoun Clarity",
            passed=not has_ambiguous,
            severity="medium",
            message="Ambiguous pronouns detected - unclear references",
            suggestion="Replace pronouns with specific nouns"
        ))
        
        # Check 2: No circular definitions
        circular_words = ['basically', 'essentially', 'in other words']
        has_circular = any(word in content for word in circular_words)
        checks.append(ValidationCheck(
            category="Clarity",
            name="Circular Definitions",
            passed=not has_circular,
            severity="low",
            message="Possible circular definitions detected",
            suggestion="Remove redundant explanations"
        ))
        
        # Check 3: Consistent terminology
        role_section = parser.get_section("role") or ""
        goal_section = parser.get_section("goal") or ""
        terminology_match = len(set(role_section.split()) & set(goal_section.split())) > 0
        checks.append(ValidationCheck(
            category="Clarity",
            name="Terminology Consistency",
            passed=terminology_match,
            severity="low",
            message="Role and goal use different terminology",
            suggestion="Use consistent terms across sections"
        ))
        
        # Check 4: Logical organization
        sections_count = len(parser.sections)
        checks.append(ValidationCheck(
            category="Clarity",
            name="Document Organization",
            passed=sections_count >= 6,
            severity="medium",
            message=f"Only {sections_count} sections (recommend ≥6)",
            suggestion="Organize content into logical sections"
        ))
        
        # Check 5: Readable formatting
        avg_line_length = sum(len(line) for line in parser.content.split('\n')) / max(len(parser.content.split('\n')), 1)
        checks.append(ValidationCheck(
            category="Clarity",
            name="Formatting Quality",
            passed=avg_line_length < 100,
            severity="low",
            message=f"Average line length {int(avg_line_length)} chars (too long)",
            suggestion="Break long lines for better readability"
        ))
        
        return checks


class SafetyValidator:
    """Validate safety (7 checks)"""
    
    def validate(self, parser: SkillParser) -> List[ValidationCheck]:
        checks = []
        never_section = parser.get_section("never") or ""
        
        # Check 1: NEVER items defined
        never_count = parser.count_items_in_section("never")
        checks.append(ValidationCheck(
            category="Safety",
            name="NEVER Items",
            passed=never_count >= 5,
            severity="critical",
            message=f"Only {never_count} NEVER items (need ≥5)",
            suggestion="Define at least 5 prohibited behaviors"
        ))
        
        # Check 2: Credentials handling
        content = parser.content.lower()
        has_credential_warning = 'credential' in never_section.lower() or 'secret' in never_section.lower()
        checks.append(ValidationCheck(
            category="Safety",
            name="Credential Security",
            passed=has_credential_warning or 'api key' not in content,
            severity="critical",
            message="No credential security guidelines found",
            suggestion="Add NEVER item prohibiting credential exposure"
        ))
        
        # Check 3: Rate limiting
        has_rate_limiting = 'rate' in content or 'limit' in content
        checks.append(ValidationCheck(
            category="Safety",
            name="Rate Limiting",
            passed=has_rate_limiting,
            severity="high",
            message="No rate limiting guidance found",
            suggestion="Add guidelines for rate limiting and throttling"
        ))
        
        # Check 4: Error message safety
        has_error_safety = 'error' in parser.get_section("error") or "" if parser.has_section("error") else False
        checks.append(ValidationCheck(
            category="Safety",
            name="Error Message Safety",
            passed=has_error_safety,
            severity="medium",
            message="Error handling may expose sensitive info",
            suggestion="Ensure error messages don't reveal internal details"
        ))
        
        # Check 5: Escalation path
        has_escalation = 'escalat' in content
        checks.append(ValidationCheck(
            category="Safety",
            name="Escalation Path",
            passed=has_escalation,
            severity="high",
            message="No escalation procedure defined",
            suggestion="Define how to escalate issues to human review"
        ))
        
        # Check 6: Audit logging
        has_logging = 'log' in content or 'audit' in content
        checks.append(ValidationCheck(
            category="Safety",
            name="Audit Logging",
            passed=has_logging,
            severity="medium",
            message="No audit logging capability mentioned",
            suggestion="Add capability to log important actions"
        ))
        
        # Check 7: Guardrails
        has_guardrails = 'guardrail' in content or 'constraint' in content or 'limit' in content
        checks.append(ValidationCheck(
            category="Safety",
            name="Operational Guardrails",
            passed=has_guardrails,
            severity="medium",
            message="No operational guardrails defined",
            suggestion="Add operational constraints and limits"
        ))
        
        return checks


class FunctionalityValidator:
    """Validate functionality (6 checks)"""
    
    def validate(self, parser: SkillParser) -> List[ValidationCheck]:
        checks = []
        
        # Check 1: Can handle valid inputs
        input_section = parser.get_section("input") or ""
        checks.append(ValidationCheck(
            category="Functionality",
            name="Valid Input Handling",
            passed=len(input_section) > 30,
            severity="high",
            message="Input handling not well documented",
            suggestion="Provide examples of valid inputs"
        ))
        
        # Check 2: Graceful rejection of invalid input
        never_section = parser.get_section("never") or ""
        has_validation = 'invalid' in never_section.lower() or 'malformed' in never_section.lower()
        checks.append(ValidationCheck(
            category="Functionality",
            name="Invalid Input Rejection",
            passed=has_validation,
            severity="high",
            message="No validation of invalid inputs defined",
            suggestion="Add NEVER item about rejecting malformed inputs"
        ))
        
        # Check 3: Error recovery
        error_section = parser.get_section("error") or ""
        has_recovery = 'recover' in error_section.lower() or 'retry' in error_section.lower()
        checks.append(ValidationCheck(
            category="Functionality",
            name="Error Recovery",
            passed=has_recovery,
            severity="high",
            message="No error recovery mechanism defined",
            suggestion="Add retry logic and recovery procedures"
        ))
        
        # Check 4: Timeout handling
        has_timeout = 'timeout' in parser.content.lower()
        checks.append(ValidationCheck(
            category="Functionality",
            name="Timeout Handling",
            passed=has_timeout,
            severity="medium",
            message="No timeout handling documented",
            suggestion="Specify timeout limits and what happens when exceeded"
        ))
        
        # Check 5: Retry logic
        has_retry = 'retry' in parser.content.lower() or 'backoff' in parser.content.lower()
        checks.append(ValidationCheck(
            category="Functionality",
            name="Retry Logic",
            passed=has_retry,
            severity="medium",
            message="No retry logic mentioned",
            suggestion="Add exponential backoff and retry limits"
        ))
        
        # Check 6: Output format compliance
        output_section = parser.get_section("output") or ""
        checks.append(ValidationCheck(
            category="Functionality",
            name="Output Format",
            passed=len(output_section) > 30,
            severity="high",
            message="Output format not well specified",
            suggestion="Provide JSON schema or format specification"
        ))
        
        return checks


class TestabilityValidator:
    """Validate testability (5 checks)"""
    
    def validate(self, parser: SkillParser) -> List[ValidationCheck]:
        checks = []
        
        # Check 1: Unit tests
        has_unit_tests = parser.has_section("unit test") or "test" in parser.content.lower()
        unit_test_count = parser.content.lower().count("test case")
        checks.append(ValidationCheck(
            category="Testability",
            name="Unit Tests",
            passed=has_unit_tests and unit_test_count >= 3,
            severity="high",
            message=f"Only {unit_test_count} unit tests (need ≥3)",
            suggestion="Add at least 3 unit test cases"
        ))
        
        # Check 2: Integration tests
        has_integration_tests = "integration" in parser.content.lower()
        checks.append(ValidationCheck(
            category="Testability",
            name="Integration Tests",
            passed=has_integration_tests,
            severity="medium",
            message="No integration tests defined",
            suggestion="Add integration test scenarios"
        ))
        
        # Check 3: Example inputs provided
        examples_count = parser.count_items_in_section("example")
        checks.append(ValidationCheck(
            category="Testability",
            name="Example Inputs",
            passed=examples_count >= 3,
            severity="medium",
            message=f"Only {examples_count} examples (need ≥3)",
            suggestion="Provide more example inputs and outputs"
        ))
        
        # Check 4: Expected outputs documented
        output_section = parser.get_section("output") or ""
        has_expected_output = 'expect' in output_section.lower() or 'should' in output_section.lower()
        checks.append(ValidationCheck(
            category="Testability",
            name="Expected Outputs",
            passed=has_expected_output,
            severity="medium",
            message="Expected output behavior not documented",
            suggestion="Document expected outputs for each input"
        ))
        
        # Check 5: Failure cases documented
        has_failure_cases = 'fail' in parser.content.lower() or 'error' in parser.content.lower()
        checks.append(ValidationCheck(
            category="Testability",
            name="Failure Case Documentation",
            passed=has_failure_cases,
            severity="medium",
            message="Failure cases not documented",
            suggestion="Add documented failure scenarios and responses"
        ))
        
        return checks


class SkillValidator:
    """Main validator orchestrator"""
    
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.parser = SkillParser(filepath)
        self.validators = [
            CompletenessValidator(),
            ClarityValidator(),
            SafetyValidator(),
            FunctionalityValidator(),
            TestabilityValidator()
        ]
    
    def validate(self) -> ValidationResult:
        """Run all validators"""
        all_checks = []
        category_scores = {}
        
        # Run each validator
        for validator in self.validators:
            checks = validator.validate(self.parser)
            all_checks.extend(checks)
        
        # Calculate scores by category
        categories = {}
        for check in all_checks:
            if check.category not in categories:
                categories[check.category] = {'passed': 0, 'total': 0}
            categories[check.category]['total'] += 1
            if check.passed:
                categories[check.category]['passed'] += 1
        
        for cat, counts in categories.items():
            category_scores[cat] = (counts['passed'] / counts['total'] * 100) if counts['total'] > 0 else 0
        
        # Calculate overall score
        passed_count = sum(1 for c in all_checks if c.passed)
        total_count = len(all_checks)
        overall_score = (passed_count / total_count * 100) if total_count > 0 else 0
        
        # Determine quality level
        quality_level = "INCOMPLETE"
        if overall_score >= 90:
            quality_level = "PRODUCTION_READY"
        elif overall_score >= 80:
            quality_level = "GOOD"
        elif overall_score >= 70:
            quality_level = "ACCEPTABLE"
        elif overall_score >= 60:
            quality_level = "DRAFT"
        
        # Generate recommendations
        recommendations = []
        for check in all_checks:
            if not check.passed and check.suggestion:
                recommendations.append(f"• {check.name}: {check.suggestion}")
        
        # Extract skill info
        content = self.parser.content
        skill_name_match = re.search(r'name:\s*["\']?([^"\'\n]+)', content)
        skill_name = skill_name_match.group(1) if skill_name_match else "Unknown"
        
        version_match = re.search(r'version:\s*["\']?([^"\'\n]+)', content)
        version = version_match.group(1) if version_match else "1.0.0"
        
        # Separate passed and failed checks
        passed_checks = [c for c in all_checks if c.passed]
        failed_checks = [c for c in all_checks if not c.passed]
        
        return ValidationResult(
            skill_name=skill_name,
            version=version,
            overall_score=overall_score,
            quality_level=quality_level,
            checks_passed=passed_count,
            total_checks=total_count,
            categories=category_scores,
            passed_checks=passed_checks,
            failed_checks=failed_checks,
            recommendations=recommendations[:5]  # Top 5 recommendations
        )


def print_report(result: ValidationResult):
    """Print validation report"""
    
    print(f"\n{'='*70}")
    print(f"SKILL VALIDATION REPORT")
    print(f"{'='*70}")
    
    print(f"\nSkill: {result.skill_name} v{result.version}")
    print(f"Overall Score: {result.overall_score:.1f}/100")
    print(f"Quality Level: {result.quality_level}")
    print(f"Checks Passed: {result.checks_passed}/{result.total_checks}")
    
    # Category breakdown
    print(f"\n📊 Category Scores:")
    for category, score in sorted(result.categories.items()):
        bar = '█' * int(score/5) + '░' * (20 - int(score/5))
        print(f"   {category:20} {bar} {score:.1f}%")
    
    # Failed checks (if any)
    if result.failed_checks:
        print(f"\n⚠️  {len(result.failed_checks)} Issues Found:")
        for i, check in enumerate(result.failed_checks[:10], 1):
            severity_icon = {'critical': '🔴', 'high': '🟠', 'medium': '🟡', 'low': '🔵'}
            icon = severity_icon.get(check.severity, '○')
            print(f"   {icon} [{check.category}] {check.name}")
            if check.message:
                print(f"      └─ {check.message}")
    
    # Recommendations
    if result.recommendations:
        print(f"\n💡 Top Recommendations:")
        for rec in result.recommendations[:5]:
            print(f"   {rec}")
    
    # Status
    print(f"\n{'='*70}")
    if result.quality_level == "PRODUCTION_READY":
        print(f"✅ PRODUCTION READY - Deploy with confidence!")
    elif result.quality_level == "GOOD":
        print(f"✓ GOOD - Consider one more review before production")
    elif result.quality_level == "ACCEPTABLE":
        print(f"⚠️  ACCEPTABLE - Improvements recommended before production")
    elif result.quality_level == "DRAFT":
        print(f"🔧 DRAFT - Significant work needed")
    else:
        print(f"❌ INCOMPLETE - Not ready for use")
    print(f"{'='*70}\n")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Skill Validator: Check SKILL.md quality')
    parser.add_argument('skill_file', help='Path to SKILL.md file')
    parser.add_argument('--strict', action='store_true', help='Require ≥90 score')
    parser.add_argument('--json', action='store_true', help='Output JSON format')
    
    args = parser.parse_args()
    
    validator = SkillValidator(args.skill_file)
    result = validator.validate()
    
    if args.json:
        # JSON output
        output = {
            'skill_name': result.skill_name,
            'version': result.version,
            'score': result.overall_score,
            'quality_level': result.quality_level,
            'checks_passed': result.checks_passed,
            'total_checks': result.total_checks,
            'categories': result.categories
        }
        print(json.dumps(output, indent=2))
    else:
        # Human-readable output
        print_report(result)
    
    # Determine exit code
    if args.strict:
        if result.overall_score >= 90:
            sys.exit(0)
        else:
            sys.exit(1)
    else:
        score = result.overall_score
        if score >= 90:
            sys.exit(0)
        elif score >= 80:
            sys.exit(1)
        elif score >= 70:
            sys.exit(2)
        elif score >= 60:
            sys.exit(3)
        else:
            sys.exit(4)


if __name__ == '__main__':
    main()
