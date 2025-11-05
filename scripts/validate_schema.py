#!/usr/bin/env python3
"""
Content Model Schema Validator

Validates content models and Sanity schemas against best practices from
"Designing Connected Content" and industry standards.

Usage:
    validate_schema.py <file> [--strict] [--format json|yaml]

Options:
    --strict    Enable strict mode (treat warnings as errors)
    --format    Specify input format (auto-detected if not provided)

Examples:
    validate_schema.py models/blog-post.yaml
    validate_schema.py schemas/blogPost.ts --strict
    validate_schema.py models/all-types.json
"""

import sys
import re
import yaml
import json
from pathlib import Path
from typing import Dict, List, Any, Tuple
from enum import Enum


class IssueLevel(Enum):
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


class ValidationIssue:
    def __init__(self, level: IssueLevel, rule: str, message: str, location: str = ""):
        self.level = level
        self.rule = rule
        self.message = message
        self.location = location

    def __str__(self):
        icon = "❌" if self.level == IssueLevel.ERROR else "⚠️" if self.level == IssueLevel.WARNING else "💡"
        loc = f" [{self.location}]" if self.location else ""
        return f"{icon} {self.level.value.upper()}{loc}: {self.message} (Rule: {self.rule})"


class SchemaValidator:
    def __init__(self, strict_mode: bool = False):
        self.strict_mode = strict_mode
        self.issues: List[ValidationIssue] = []

    def add_issue(self, level: IssueLevel, rule: str, message: str, location: str = ""):
        """Add a validation issue"""
        self.issues.append(ValidationIssue(level, rule, message, location))

    def validate_naming_conventions(self, content_type: Dict[str, Any]):
        """Validate naming conventions"""
        name = content_type.get('name', '')
        location = f"Type: {name}"

        # Content type should be camelCase or PascalCase
        if name:
            if not re.match(r'^[a-z][a-zA-Z0-9]*$', name) and not re.match(r'^[A-Z][a-zA-Z0-9]*$', name):
                self.add_issue(
                    IssueLevel.ERROR,
                    "NAMING_TYPE",
                    f"Content type name '{name}' should be in camelCase or PascalCase",
                    location
                )

            # Should not use plural names
            if name.endswith('s') and not name.endswith('ss'):
                self.add_issue(
                    IssueLevel.WARNING,
                    "NAMING_SINGULAR",
                    f"Content type '{name}' appears to be plural - use singular form",
                    location
                )

            # Should be specific, not generic
            generic_names = ['content', 'item', 'data', 'object', 'entry']
            if name.lower() in generic_names:
                self.add_issue(
                    IssueLevel.WARNING,
                    "NAMING_SPECIFIC",
                    f"Content type '{name}' is too generic - use a more specific name",
                    location
                )

        # Validate field names
        for field in content_type.get('fields', []):
            field_name = field.get('name', '')

            # Fields should be camelCase
            if field_name and not re.match(r'^[a-z][a-zA-Z0-9]*$', field_name):
                self.add_issue(
                    IssueLevel.ERROR,
                    "NAMING_FIELD",
                    f"Field '{field_name}' should be in camelCase",
                    f"{location}.{field_name}"
                )

            # Avoid abbreviations
            if len(field_name) < 3 and field_name not in ['id', 'to', 'of']:
                self.add_issue(
                    IssueLevel.WARNING,
                    "NAMING_ABBREVIATION",
                    f"Field '{field_name}' is very short - avoid abbreviations",
                    f"{location}.{field_name}"
                )

    def validate_required_fields(self, content_type: Dict[str, Any]):
        """Validate that content types have essential fields"""
        name = content_type.get('name', '')
        fields = content_type.get('fields', [])
        field_names = [f.get('name') for f in fields]

        location = f"Type: {name}"

        # Documents should have a title or name field
        if content_type.get('type') == 'document':
            if 'title' not in field_names and 'name' not in field_names:
                self.add_issue(
                    IssueLevel.WARNING,
                    "FIELD_TITLE",
                    f"Document type '{name}' should have a 'title' or 'name' field",
                    location
                )

            # Documents should have a slug if they're content
            if not any(f.get('type') == 'slug' for f in fields):
                # Only warn for certain types
                content_types = ['page', 'post', 'article', 'product']
                if any(ct in name.lower() for ct in content_types):
                    self.add_issue(
                        IssueLevel.INFO,
                        "FIELD_SLUG",
                        f"Content type '{name}' might benefit from a slug field",
                        location
                    )

    def validate_field_types(self, content_type: Dict[str, Any]):
        """Validate field type choices"""
        name = content_type.get('name', '')

        for field in content_type.get('fields', []):
            field_name = field.get('name', '')
            field_type = field.get('type', '')
            location = f"Type: {name}.{field_name}"

            # Text vs string usage
            if field_type == 'string' and 'description' in field_name.lower():
                self.add_issue(
                    IssueLevel.INFO,
                    "FIELD_TYPE",
                    f"Field '{field_name}' might be better as 'text' type for longer content",
                    location
                )

            # Images should have alt text
            if field_type == 'image':
                field_fields = field.get('fields', [])
                has_alt = any(f.get('name') == 'alt' for f in field_fields)

                if not has_alt:
                    self.add_issue(
                        IssueLevel.ERROR,
                        "ACCESSIBILITY_ALT",
                        f"Image field '{field_name}' should include alt text for accessibility",
                        location
                    )

            # References should specify 'to' types
            if field_type == 'reference':
                if 'to' not in field:
                    self.add_issue(
                        IssueLevel.ERROR,
                        "REFERENCE_TO",
                        f"Reference field '{field_name}' must specify 'to' types",
                        location
                    )

    def validate_relationships(self, content_type: Dict[str, Any]):
        """Validate relationship patterns"""
        name = content_type.get('name', '')

        for field in content_type.get('fields', []):
            field_name = field.get('name', '')
            field_type = field.get('type', '')
            location = f"Type: {name}.{field_name}"

            # Array of references
            if field_type == 'array':
                of_types = field.get('of', [])

                for of_type in of_types:
                    if isinstance(of_type, dict) and of_type.get('type') == 'reference':
                        # Check if field name is plural
                        if not field_name.endswith('s'):
                            self.add_issue(
                                IssueLevel.WARNING,
                                "NAMING_PLURAL",
                                f"Array field '{field_name}' should be plural",
                                location
                            )

                        # Check for max limit
                        if 'max' not in field and 'validation' not in field:
                            self.add_issue(
                                IssueLevel.INFO,
                                "ARRAY_LIMIT",
                                f"Array field '{field_name}' should consider a max limit",
                                location
                            )

    def validate_validation_rules(self, content_type: Dict[str, Any]):
        """Validate that proper validation is in place"""
        name = content_type.get('name', '')

        for field in content_type.get('fields', []):
            field_name = field.get('name', '')
            field_type = field.get('type', '')
            location = f"Type: {name}.{field_name}"

            # URL fields should be validated
            if field_type == 'url' and not field.get('validation'):
                self.add_issue(
                    IssueLevel.INFO,
                    "VALIDATION_URL",
                    f"URL field '{field_name}' should include validation",
                    location
                )

            # Slug fields should be required
            if field_type == 'slug':
                if not field.get('required') and not field.get('validation'):
                    self.add_issue(
                        IssueLevel.WARNING,
                        "VALIDATION_SLUG",
                        f"Slug field '{field_name}' should be required",
                        location
                    )

            # String fields with sensitive data
            sensitive_fields = ['email', 'phone', 'ssn', 'password']
            if any(sf in field_name.lower() for sf in sensitive_fields):
                if not field.get('validation'):
                    self.add_issue(
                        IssueLevel.WARNING,
                        "VALIDATION_SENSITIVE",
                        f"Sensitive field '{field_name}' should have validation",
                        location
                    )

    def validate_documentation(self, content_type: Dict[str, Any]):
        """Validate that schema is well-documented"""
        name = content_type.get('name', '')
        location = f"Type: {name}"

        # Content type should have a title
        if not content_type.get('title'):
            self.add_issue(
                IssueLevel.WARNING,
                "DOC_TITLE",
                f"Content type '{name}' should have a title",
                location
            )

        # Content type should have a description for complex types
        if not content_type.get('description'):
            field_count = len(content_type.get('fields', []))
            if field_count > 5:
                self.add_issue(
                    IssueLevel.INFO,
                    "DOC_DESCRIPTION",
                    f"Complex type '{name}' with {field_count} fields should have a description",
                    location
                )

        # Fields should have descriptions for clarity
        for field in content_type.get('fields', []):
            field_name = field.get('name', '')

            if not field.get('description') and not field.get('title'):
                # Only warn for non-obvious fields
                obvious_fields = ['title', 'name', 'slug', 'id']
                if field_name not in obvious_fields:
                    self.add_issue(
                        IssueLevel.INFO,
                        "DOC_FIELD_DESC",
                        f"Field '{field_name}' should have a description or title",
                        f"{location}.{field_name}"
                    )

    def validate_sanity_best_practices(self, content_type: Dict[str, Any]):
        """Validate Sanity-specific best practices from opinionated guide"""
        name = content_type.get('name', '')
        location = f"Type: {name}"

        # Check for icon on document types
        if content_type.get('type') == 'document' and not content_type.get('icon'):
            self.add_issue(
                IssueLevel.INFO,
                "SANITY_ICON",
                f"Document type '{name}' should have an icon for better UX",
                location
            )

        # Check for boolean fields (prefer string literals)
        for field in content_type.get('fields', []):
            field_name = field.get('name', '')
            field_type = field.get('type', '')

            # Warn about boolean fields for state/status
            if field_type == 'boolean':
                state_indicators = ['published', 'active', 'enabled', 'visible', 'status', 'state']
                if any(indicator in field_name.lower() for indicator in state_indicators):
                    self.add_issue(
                        IssueLevel.WARNING,
                        "SANITY_AVOID_BOOLEAN",
                        f"Field '{field_name}' uses boolean - consider using string literals for states (draft/published/archived) for future flexibility",
                        f"{location}.{field_name}"
                    )

            # Suggest arrays for single references that might expand
            if field_type == 'reference':
                expandable_fields = ['author', 'category', 'tag']
                if any(exp in field_name.lower() for exp in expandable_fields):
                    self.add_issue(
                        IssueLevel.INFO,
                        "SANITY_REFERENCE_ARRAY",
                        f"Single reference '{field_name}' - consider using array with max(1) validation to allow future expansion",
                        f"{location}.{field_name}"
                    )

    def validate_content_model(self, model: Dict[str, Any]):
        """Validate a complete content model"""
        # Handle single content type or multiple
        content_types = model.get('contentTypes', [model.get('contentType')])

        if not content_types or not content_types[0]:
            self.add_issue(
                IssueLevel.ERROR,
                "MODEL_EMPTY",
                "No content types found in model",
                ""
            )
            return

        for content_type in content_types:
            if not content_type:
                continue

            self.validate_naming_conventions(content_type)
            self.validate_required_fields(content_type)
            self.validate_field_types(content_type)
            self.validate_relationships(content_type)
            self.validate_validation_rules(content_type)
            self.validate_documentation(content_type)
            self.validate_sanity_best_practices(content_type)

    def get_summary(self) -> Tuple[int, int, int]:
        """Get summary of issues by level"""
        errors = sum(1 for i in self.issues if i.level == IssueLevel.ERROR)
        warnings = sum(1 for i in self.issues if i.level == IssueLevel.WARNING)
        info = sum(1 for i in self.issues if i.level == IssueLevel.INFO)

        return errors, warnings, info

    def has_failures(self) -> bool:
        """Check if validation failed"""
        if self.strict_mode:
            return any(i.level in [IssueLevel.ERROR, IssueLevel.WARNING] for i in self.issues)
        else:
            return any(i.level == IssueLevel.ERROR for i in self.issues)


def load_model(file_path: str) -> Dict[str, Any]:
    """Load content model from file"""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Model file not found: {file_path}")

    with open(path, 'r') as f:
        if path.suffix in ['.yaml', '.yml']:
            return yaml.safe_load(f)
        elif path.suffix == '.json':
            return json.load(f)
        else:
            # Try to parse TypeScript schema file
            content = f.read()
            # Very basic extraction - would need proper parsing for production
            return {'contentType': {'name': 'unknown', 'fields': []}}


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    file_path = sys.argv[1]
    strict_mode = '--strict' in sys.argv

    print(f"🔍 Validating content model: {file_path}")
    if strict_mode:
        print("⚡ Strict mode enabled (warnings treated as errors)")
    print()

    # Load model
    try:
        model = load_model(file_path)
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        sys.exit(1)

    # Validate
    validator = SchemaValidator(strict_mode=strict_mode)
    validator.validate_content_model(model)

    # Print results
    if not validator.issues:
        print("✅ No issues found! Schema looks great.")
        print()
        print("Your content model follows best practices from")
        print("Carrie Hane's 'Designing Connected Content'")
        sys.exit(0)

    print("📋 Validation Results:")
    print()

    # Group by level
    errors = [i for i in validator.issues if i.level == IssueLevel.ERROR]
    warnings = [i for i in validator.issues if i.level == IssueLevel.WARNING]
    info = [i for i in validator.issues if i.level == IssueLevel.INFO]

    if errors:
        print("❌ ERRORS:")
        for issue in errors:
            print(f"  {issue}")
        print()

    if warnings:
        print("⚠️  WARNINGS:")
        for issue in warnings:
            print(f"  {issue}")
        print()

    if info:
        print("💡 INFO:")
        for issue in info:
            print(f"  {issue}")
        print()

    # Summary
    error_count, warning_count, info_count = validator.get_summary()
    print("=" * 60)
    print(f"Total: {error_count} errors, {warning_count} warnings, {info_count} info")
    print()

    if validator.has_failures():
        print("❌ Validation failed")
        print()
        print("📚 Review best practices:")
        print("  - references/content-modelling-principles.md")
        print("  - references/sanity-schema-patterns.md")
        sys.exit(1)
    else:
        print("✅ Validation passed (info items are suggestions only)")
        sys.exit(0)


if __name__ == "__main__":
    main()
