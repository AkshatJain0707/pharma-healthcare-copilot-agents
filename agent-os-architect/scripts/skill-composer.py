#!/usr/bin/env python3
"""
SKILL COMPOSER v2.0
Advanced Skill Composition Engine

Purpose:
  - Load multiple SKILL.md files
  - Detect and resolve conflicts
  - Compose into unified SKILL.md
  - Generate execution plan
  - Validate compatibility

Usage:
  python skill-composer.py --skills skill1.md skill2.md skill3.md --output composed.md

Architecture:
  1. Parser: Load and parse SKILL.md files
  2. Analyzer: Detect dependencies, conflicts, patterns
  3. Composer: Merge into unified skill
  4. Validator: Check compatibility and quality
  5. Generator: Output composed SKILL.md
"""

import json
import yaml
import re
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, field
from enum import Enum
import hashlib
from datetime import datetime
import argparse


class CompositionType(Enum):
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    CONDITIONAL = "conditional"
    HIERARCHICAL = "hierarchical"


@dataclass
class SkillCapability:
    name: str
    description: str
    tools: List[str] = field(default_factory=list)
    inputs: Dict = field(default_factory=dict)
    outputs: Dict = field(default_factory=dict)


@dataclass
class SkillDefinition:
    name: str
    version: str
    role: str
    primary_goal: str
    capabilities: List[SkillCapability] = field(default_factory=list)
    tools: List[str] = field(default_factory=list)
    inputs: Dict = field(default_factory=dict)
    outputs: Dict = field(default_factory=dict)
    never_items: List[str] = field(default_factory=list)
    examples: List[Dict] = field(default_factory=list)
    error_handling: Dict = field(default_factory=dict)
    dependencies: List[str] = field(default_factory=list)
    metadata: Dict = field(default_factory=dict)


class SkillParser:
    """Parse SKILL.md files into structured format"""
    
    def __init__(self):
        self.parsed_skills = {}
    
    def parse_file(self, filepath: str) -> SkillDefinition:
        """Parse a SKILL.md file"""
        try:
            with open(filepath, 'r') as f:
                content = f.read()
            
            # Extract frontmatter (YAML between --- markers)
            frontmatter_match = re.search(r'^---\n(.*?)\n---', content, re.DOTALL)
            if not frontmatter_match:
                raise ValueError(f"No frontmatter found in {filepath}")
            
            frontmatter_text = frontmatter_match.group(1)
            metadata = yaml.safe_load(frontmatter_text) or {}
            
            # Extract main sections
            body_text = content[frontmatter_match.end():]
            
            skill = SkillDefinition(
                name=metadata.get('name', 'unknown'),
                version=metadata.get('version', '1.0.0'),
                role=metadata.get('role', ''),
                primary_goal=metadata.get('primary_goal', ''),
                tools=metadata.get('tools', []),
                never_items=metadata.get('never_items', []),
                metadata=metadata
            )
            
            self.parsed_skills[skill.name] = skill
            return skill
            
        except Exception as e:
            print(f"❌ Error parsing {filepath}: {e}")
            raise
    
    def parse_multiple(self, filepaths: List[str]) -> Dict[str, SkillDefinition]:
        """Parse multiple SKILL.md files"""
        for filepath in filepaths:
            try:
                self.parse_file(filepath)
            except Exception as e:
                print(f"⚠️  Skipping {filepath}: {e}")
        
        return self.parsed_skills


class ConflictDetector:
    """Detect conflicts between skills"""
    
    @staticmethod
    def detect_tool_conflicts(skills: Dict[str, SkillDefinition]) -> Dict[str, List[str]]:
        """Find duplicate tools"""
        tool_map = {}
        conflicts = {}
        
        for skill_name, skill in skills.items():
            for tool in skill.tools:
                if tool not in tool_map:
                    tool_map[tool] = []
                tool_map[tool].append(skill_name)
        
        for tool, skill_names in tool_map.items():
            if len(skill_names) > 1:
                conflicts[tool] = skill_names
        
        return conflicts
    
    @staticmethod
    def detect_role_conflicts(skills: Dict[str, SkillDefinition]) -> List[Tuple[str, str]]:
        """Find incompatible roles"""
        roles_roles = [(s1.name, s1.role) for s1 in skills.values()]
        conflicts = []
        
        for i, (name1, role1) in enumerate(roles_roles):
            for name2, role2 in roles_roles[i+1:]:
                # Check for contradictory roles
                if _are_roles_contradictory(role1, role2):
                    conflicts.append((name1, name2))
        
        return conflicts
    
    @staticmethod
    def detect_never_item_violations(skills: Dict[str, SkillDefinition]) -> List[Tuple[str, str, str]]:
        """Check if one skill violates another's NEVER items"""
        violations = []
        
        for skill1_name, skill1 in skills.items():
            for never_item in skill1.never_items:
                # Check if another skill might violate this
                for skill2_name, skill2 in skills.items():
                    if skill1_name != skill2_name:
                        if _might_violate_never(never_item, skill2):
                            violations.append((skill1_name, skill2_name, never_item))
        
        return violations
    
    @staticmethod
    def analyze_dependencies(skills: Dict[str, SkillDefinition]) -> Dict[str, List[str]]:
        """Build dependency graph"""
        dependencies = {name: [] for name in skills.keys()}
        
        for skill_name, skill in skills.items():
            for dep in skill.dependencies:
                if dep in skills:
                    dependencies[skill_name].append(dep)
        
        return dependencies


class CompositionPlanner:
    """Plan how to compose skills"""
    
    def __init__(self, skills: Dict[str, SkillDefinition]):
        self.skills = skills
        self.dependencies = self._build_dependency_graph()
    
    def _build_dependency_graph(self) -> Dict[str, List[str]]:
        """Build DAG of dependencies"""
        graph = {name: [] for name in self.skills.keys()}
        
        for skill_name, skill in self.skills.items():
            if 'compose_sequence' in skill.metadata:
                next_skill = skill.metadata.get('sequence_next')
                if next_skill:
                    graph[skill_name].append(next_skill)
            
            if 'depends_on' in skill.metadata:
                for dep in skill.metadata['depends_on']:
                    graph[skill_name].append(dep)
        
        return graph
    
    def detect_cycles(self) -> List[List[str]]:
        """Detect circular dependencies"""
        cycles = []
        visited = set()
        rec_stack = set()
        
        def dfs(node, path):
            visited.add(node)
            rec_stack.add(node)
            path.append(node)
            
            for neighbor in self.dependencies.get(node, []):
                if neighbor not in visited:
                    dfs(neighbor, path[:])
                elif neighbor in rec_stack:
                    cycle_start = path.index(neighbor)
                    cycles.append(path[cycle_start:] + [neighbor])
            
            rec_stack.remove(node)
        
        for skill in self.skills.keys():
            if skill not in visited:
                dfs(skill, [])
        
        return cycles
    
    def determine_composition_type(self) -> CompositionType:
        """Determine best composition type"""
        num_skills = len(self.skills)
        has_dependencies = any(self.dependencies.values())
        
        if num_skills == 1:
            return CompositionType.SEQUENTIAL
        elif not has_dependencies:
            return CompositionType.PARALLEL
        elif num_skills <= 3:
            return CompositionType.SEQUENTIAL
        else:
            return CompositionType.HIERARCHICAL
    
    def generate_execution_plan(self) -> List[str]:
        """Generate optimal execution order"""
        # Topological sort
        visited = set()
        stack = []
        
        def visit(node):
            if node in visited:
                return
            visited.add(node)
            for dep in self.dependencies.get(node, []):
                visit(dep)
            stack.append(node)
        
        for skill in self.skills.keys():
            visit(skill)
        
        return stack


class SkillComposer:
    """Main composition engine"""
    
    def __init__(self, skills: Dict[str, SkillDefinition]):
        self.skills = skills
        self.planner = CompositionPlanner(skills)
        self.composition_type = self.planner.determine_composition_type()
        self.execution_plan = self.planner.generate_execution_plan()
    
    def compose(self) -> SkillDefinition:
        """Create unified skill from multiple skills"""
        
        # Merge basic info
        composed_name = self._generate_composed_name()
        composed_version = self._generate_composed_version()
        composed_role = self._merge_roles()
        composed_goal = self._merge_goals()
        
        # Merge tools, never items, etc.
        all_tools = self._merge_tools()
        all_never_items = self._merge_never_items()
        all_examples = self._merge_examples()
        
        # Create composed skill
        composed = SkillDefinition(
            name=composed_name,
            version=composed_version,
            role=composed_role,
            primary_goal=composed_goal,
            tools=all_tools,
            never_items=all_never_items,
            examples=all_examples,
            metadata={
                'composition_type': self.composition_type.value,
                'execution_plan': self.execution_plan,
                'component_skills': list(self.skills.keys()),
                'composed_date': datetime.now().isoformat(),
                'composition_engine': 'skill-composer-v2.0'
            }
        )
        
        return composed
    
    def _generate_composed_name(self) -> str:
        """Generate name for composed skill"""
        skill_names = [s.replace('-', '_') for s in self.skills.keys()]
        return '_'.join(skill_names)
    
    def _generate_composed_version(self) -> str:
        """Generate version for composed skill"""
        versions = [s.version for s in self.skills.values()]
        # Use highest version + increment
        return "1.0.0-composed"
    
    def _merge_roles(self) -> str:
        """Merge roles from multiple skills"""
        roles = [s.role for s in self.skills.values() if s.role]
        return "\n\n".join(f"• {role}" for role in roles) if roles else "Multi-role skill"
    
    def _merge_goals(self) -> str:
        """Merge primary goals"""
        goals = [s.primary_goal for s in self.skills.values() if s.primary_goal]
        return " → ".join(goals) if goals else "Undefined"
    
    def _merge_tools(self) -> List[str]:
        """Combine all tools, removing duplicates"""
        all_tools = set()
        for skill in self.skills.values():
            all_tools.update(skill.tools)
        return sorted(list(all_tools))
    
    def _merge_never_items(self) -> List[str]:
        """Combine all NEVER items"""
        all_never_items = []
        for skill in self.skills.values():
            all_never_items.extend(skill.never_items)
        # Remove duplicates while preserving order
        return list(dict.fromkeys(all_never_items))
    
    def _merge_examples(self) -> List[Dict]:
        """Combine examples from all skills"""
        all_examples = []
        for skill_name, skill in self.skills.items():
            for example in skill.examples:
                example['from_skill'] = skill_name
                all_examples.append(example)
        return all_examples


class SkillValidator:
    """Validate composed skills"""
    
    def __init__(self, skill: SkillDefinition):
        self.skill = skill
        self.errors = []
        self.warnings = []
    
    def validate(self) -> Tuple[bool, List[str], List[str]]:
        """Run all validation checks"""
        
        # Completeness checks
        if not self.skill.name:
            self.errors.append("❌ Skill name is required")
        if not self.skill.role:
            self.warnings.append("⚠️  Skill role is empty")
        if not self.skill.primary_goal:
            self.errors.append("❌ Primary goal is required")
        if len(self.skill.never_items) < 5:
            self.warnings.append(f"⚠️  Only {len(self.skill.never_items)} NEVER items (recommend ≥5)")
        
        # Tool checks
        if len(self.skill.tools) == 0:
            self.warnings.append("⚠️  No tools defined")
        
        # Examples checks
        if len(self.skill.examples) < 3:
            self.warnings.append(f"⚠️  Only {len(self.skill.examples)} examples (recommend ≥3)")
        
        # Composition checks
        if 'component_skills' in self.skill.metadata:
            if len(self.skill.metadata['component_skills']) < 2:
                self.warnings.append("⚠️  Composition with less than 2 skills")
        
        is_valid = len(self.errors) == 0
        return is_valid, self.errors, self.warnings


class SkillGenerator:
    """Generate SKILL.md output"""
    
    @staticmethod
    def generate_markdown(skill: SkillDefinition) -> str:
        """Generate SKILL.md markdown format"""
        
        # Frontmatter
        frontmatter = {
            'name': skill.name,
            'version': skill.version,
            'role': skill.role,
            'primary_goal': skill.primary_goal,
            'tools': skill.tools,
            'never_items': skill.never_items[:5],  # First 5
            'metadata': skill.metadata
        }
        
        frontmatter_yaml = yaml.dump(frontmatter, default_flow_style=False)
        
        # Body
        body = f"""
# {skill.name.replace('_', ' ').title()}

## Identity
- **Name**: {skill.name}
- **Version**: {skill.version}
- **Type**: Composed Skill
- **Composition**: {skill.metadata.get('composition_type', 'unknown')}

## Role
{skill.role}

## Primary Goal
{skill.primary_goal}

## Tools
"""
        for tool in skill.tools:
            body += f"- {tool}\n"
        
        body += "\n## Constitutional Constraints (NEVER Items)\n"
        for i, never_item in enumerate(skill.never_items[:8], 1):
            body += f"{i}. {never_item}\n"
        
        body += "\n## Examples\n"
        for i, example in enumerate(skill.examples[:3], 1):
            body += f"\n### Example {i}\n"
            body += f"**From**: {example.get('from_skill', 'unknown')}\n"
            body += json.dumps(example, indent=2)
        
        body += f"\n## Execution Plan\n"
        for i, step in enumerate(skill.metadata.get('execution_plan', []), 1):
            body += f"{i}. {step}\n"
        
        # Combine
        full_markdown = f"""---
{frontmatter_yaml}---

{body}

---

*Generated by Skill Composer v2.0 on {datetime.now().isoformat()}*
"""
        return full_markdown


class SkillComposerOrchestrator:
    """Main orchestrator"""
    
    def __init__(self):
        self.parser = SkillParser()
        self.detector = ConflictDetector()
    
    def run(self, skill_files: List[str], output_file: str) -> bool:
        """Main execution"""
        
        print(f"🔧 Skill Composer v2.0")
        print(f"{'='*60}")
        
        # Step 1: Parse
        print(f"\n📖 Step 1: Parsing {len(skill_files)} skill files...")
        parsed_skills = self.parser.parse_multiple(skill_files)
        print(f"✓ Parsed {len(parsed_skills)} skills")
        
        # Step 2: Detect conflicts
        print(f"\n⚔️  Step 2: Detecting conflicts...")
        tool_conflicts = self.detector.detect_tool_conflicts(parsed_skills)
        if tool_conflicts:
            print(f"⚠️  Found {len(tool_conflicts)} tool conflicts:")
            for tool, skills in tool_conflicts.items():
                print(f"   - {tool}: {', '.join(skills)}")
        else:
            print(f"✓ No tool conflicts")
        
        role_conflicts = self.detector.detect_role_conflicts(parsed_skills)
        if role_conflicts:
            print(f"⚠️  Found {len(role_conflicts)} potential role conflicts")
        
        # Step 3: Plan composition
        print(f"\n📋 Step 3: Planning composition...")
        composer = SkillComposer(parsed_skills)
        print(f"✓ Composition type: {composer.composition_type.value}")
        print(f"✓ Execution plan: {' → '.join(composer.execution_plan)}")
        
        # Step 4: Compose
        print(f"\n🔄 Step 4: Composing skills...")
        composed_skill = composer.compose()
        print(f"✓ Composed skill: {composed_skill.name}")
        
        # Step 5: Validate
        print(f"\n✅ Step 5: Validating...")
        validator = SkillValidator(composed_skill)
        is_valid, errors, warnings = validator.validate()
        
        if errors:
            print(f"❌ Errors:")
            for err in errors:
                print(f"   {err}")
        if warnings:
            print(f"⚠️  Warnings:")
            for warn in warnings:
                print(f"   {warn}")
        
        if not is_valid:
            print(f"\n❌ Validation failed!")
            return False
        
        print(f"✓ Validation passed")
        
        # Step 6: Generate output
        print(f"\n📝 Step 6: Generating SKILL.md...")
        generator = SkillGenerator()
        markdown_output = generator.generate_markdown(composed_skill)
        
        with open(output_file, 'w') as f:
            f.write(markdown_output)
        
        print(f"✓ Written to {output_file}")
        
        # Summary
        print(f"\n{'='*60}")
        print(f"✅ Composition complete!")
        print(f"   Component skills: {len(parsed_skills)}")
        print(f"   Total tools: {len(composed_skill.tools)}")
        print(f"   Total NEVER items: {len(composed_skill.never_items)}")
        print(f"   Total examples: {len(composed_skill.examples)}")
        
        return True


def _are_roles_contradictory(role1: str, role2: str) -> bool:
    """Check if two roles are contradictory"""
    contradictions = [
        ("strict", "flexible"),
        ("conservative", "aggressive"),
        ("fast", "accurate"),
    ]
    
    for word1, word2 in contradictions:
        if (word1 in role1.lower() and word2 in role2.lower()) or \
           (word2 in role1.lower() and word1 in role2.lower()):
            return True
    
    return False


def _might_violate_never(never_item: str, skill: SkillDefinition) -> bool:
    """Check if skill might violate a NEVER item"""
    never_lower = never_item.lower()
    goal_lower = skill.primary_goal.lower()
    
    # Simple heuristic: check for keyword overlap
    keywords = never_lower.split()
    return any(kw in goal_lower for kw in keywords if len(kw) > 3)


def main():
    parser = argparse.ArgumentParser(description='Skill Composer: Compose multiple skills')
    parser.add_argument('--skills', nargs='+', required=True, help='List of SKILL.md files to compose')
    parser.add_argument('--output', required=True, help='Output file path')
    parser.add_argument('--dry-run', action='store_true', help='Dry run without writing')
    
    args = parser.parse_args()
    
    orchestrator = SkillComposerOrchestrator()
    success = orchestrator.run(args.skills, args.output)
    
    exit(0 if success else 1)


if __name__ == '__main__':
    main()
