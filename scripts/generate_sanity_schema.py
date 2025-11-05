#!/usr/bin/env python3
"""
Sanity Schema Generator

Generates Sanity schema TypeScript files from content model definitions.

Usage:
    generate_sanity_schema.py <model-file.yaml> [--output <dir>]

Input Format (YAML):
    contentType:
      name: blogPost
      title: Blog Post
      type: document
      fields:
        - name: title
          title: Title
          type: string
          required: true
          maxLength: 200
        - name: slug
          type: slug
          source: title
          required: true
        - name: author
          type: reference
          to: person
          required: true
        - name: content
          type: portableText
          required: true

Example:
    generate_sanity_schema.py models/blog-post.yaml --output schemas/documents/
"""

import sys
import yaml
import json
from pathlib import Path
from typing import Dict, List, Any, Optional


def to_camel_case(snake_str: str) -> str:
    """Convert snake_case to camelCase"""
    components = snake_str.split('_')
    return components[0] + ''.join(x.title() for x in components[1:])


def to_pascal_case(text: str) -> str:
    """Convert various formats to PascalCase"""
    # Handle kebab-case, snake_case, and spaces
    words = text.replace('-', ' ').replace('_', ' ').split()
    return ''.join(word.capitalize() for word in words)


def generate_validation(field: Dict[str, Any]) -> List[str]:
    """Generate validation rules for a field"""
    validations = []

    if field.get('required'):
        validations.append("Rule.required()")

    if 'minLength' in field:
        validations.append(f"Rule.min({field['minLength']})")

    if 'maxLength' in field:
        validations.append(f"Rule.max({field['maxLength']})")

    if 'min' in field:
        validations.append(f"Rule.min({field['min']})")

    if 'max' in field:
        validations.append(f"Rule.max({field['max']})")

    if field.get('unique'):
        validations.append("Rule.unique()")

    if field.get('integer'):
        validations.append("Rule.integer()")

    return validations


def generate_field_config(field: Dict[str, Any], indent: int = 2) -> str:
    """Generate configuration for a Sanity field"""
    ind = '  ' * indent
    lines = []

    # Basic field properties
    lines.append(f"{ind}defineField({{")
    lines.append(f"{ind}  name: '{field['name']}',")

    if 'title' in field:
        lines.append(f"{ind}  title: '{field['title']}',")

    # Field type handling
    field_type = field.get('type', 'string')

    if field_type == 'reference':
        lines.append(f"{ind}  type: 'reference',")

        # Handle 'to' configuration
        to_types = field.get('to', [])
        if isinstance(to_types, str):
            to_types = [to_types]

        lines.append(f"{ind}  to: [")
        for to_type in to_types:
            lines.append(f"{ind}    {{ type: '{to_type}' }},")
        lines.append(f"{ind}  ],")

    elif field_type == 'slug':
        lines.append(f"{ind}  type: 'slug',")
        lines.append(f"{ind}  options: {{")

        if 'source' in field:
            lines.append(f"{ind}    source: '{field['source']}',")

        lines.append(f"{ind}    maxLength: {field.get('maxLength', 96)}")
        lines.append(f"{ind}  }},")

    elif field_type == 'portableText':
        lines.append(f"{ind}  type: 'array',")
        lines.append(f"{ind}  of: [{{ type: 'block' }}],")

    elif field_type == 'image':
        lines.append(f"{ind}  type: 'image',")
        lines.append(f"{ind}  options: {{")
        lines.append(f"{ind}    hotspot: true")
        lines.append(f"{ind}  }},")

        # Image fields (alt, caption)
        if field.get('includeAlt', True):
            lines.append(f"{ind}  fields: [")
            lines.append(f"{ind}    {{")
            lines.append(f"{ind}      name: 'alt',")
            lines.append(f"{ind}      type: 'string',")
            lines.append(f"{ind}      title: 'Alt Text',")
            lines.append(f"{ind}      validation: Rule => Rule.required()")
            lines.append(f"{ind}    }},")

            if field.get('includeCaption', True):
                lines.append(f"{ind}    {{")
                lines.append(f"{ind}      name: 'caption',")
                lines.append(f"{ind}      type: 'string',")
                lines.append(f"{ind}      title: 'Caption'")
                lines.append(f"{ind}    }}")

            lines.append(f"{ind}  ],")

    elif field_type == 'array':
        lines.append(f"{ind}  type: 'array',")

        # Handle array items
        of_type = field.get('of', 'string')
        if isinstance(of_type, str):
            if of_type == 'reference':
                ref_to = field.get('to', [])
                if isinstance(ref_to, str):
                    ref_to = [ref_to]

                lines.append(f"{ind}  of: [")
                lines.append(f"{ind}    {{")
                lines.append(f"{ind}      type: 'reference',")
                lines.append(f"{ind}      to: [")
                for to_type in ref_to:
                    lines.append(f"{ind}        {{ type: '{to_type}' }},")
                lines.append(f"{ind}      ]")
                lines.append(f"{ind}    }}")
                lines.append(f"{ind}  ],")
            else:
                lines.append(f"{ind}  of: [{{ type: '{of_type}' }}],")

    else:
        lines.append(f"{ind}  type: '{field_type}',")

    # Description
    if 'description' in field:
        lines.append(f"{ind}  description: '{field['description']}',")

    # Validation
    validations = generate_validation(field)
    if validations:
        validation_str = " => ".join(["Rule"] + validations)
        lines.append(f"{ind}  validation: {validation_str}")

    lines.append(f"{ind}}})")

    return '\n'.join(lines)


def generate_preview_config(content_type: Dict[str, Any], indent: int = 1) -> str:
    """Generate preview configuration"""
    ind = '  ' * indent
    lines = []

    preview = content_type.get('preview', {})

    if not preview:
        # Generate default preview from fields
        fields = content_type.get('fields', [])
        title_field = next((f['name'] for f in fields if f.get('name') == 'title'), None)
        media_field = next((f['name'] for f in fields if f.get('type') == 'image'), None)

        if title_field:
            lines.append(f"{ind}preview: {{")
            lines.append(f"{ind}  select: {{")
            lines.append(f"{ind}    title: '{title_field}',")

            if media_field:
                lines.append(f"{ind}    media: '{media_field}'")

            lines.append(f"{ind}  }}")
            lines.append(f"{ind}}}")
    else:
        lines.append(f"{ind}preview: {{")
        lines.append(f"{ind}  select: {{")

        for key, value in preview.get('select', {}).items():
            lines.append(f"{ind}    {key}: '{value}',")

        lines.append(f"{ind}  }}")

        if 'prepare' in preview:
            lines.append(f"{ind}  // Custom prepare function - implement as needed")

        lines.append(f"{ind}}}")

    return '\n'.join(lines) if lines else ''


def generate_schema_file(content_type: Dict[str, Any]) -> str:
    """Generate complete Sanity schema TypeScript file"""
    name = content_type['name']
    title = content_type.get('title', to_pascal_case(name))
    doc_type = content_type.get('type', 'document')

    lines = [
        "import { defineType, defineField } from 'sanity'",
        "",
        f"export default defineType({{",
        f"  name: '{name}',",
        f"  title: '{title}',",
        f"  type: '{doc_type}',",
    ]

    # Add description if present
    if 'description' in content_type:
        lines.append(f"  description: '{content_type['description']}',")

    # Add fields
    lines.append("  fields: [")

    for field in content_type.get('fields', []):
        field_config = generate_field_config(field)
        lines.append(field_config + ",")

    lines.append("  ],")

    # Add preview configuration
    preview_config = generate_preview_config(content_type)
    if preview_config:
        lines.append(preview_config)

    lines.append("})")
    lines.append("")

    return '\n'.join(lines)


def load_model(file_path: str) -> Dict[str, Any]:
    """Load content model from YAML or JSON file"""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Model file not found: {file_path}")

    with open(path, 'r') as f:
        if path.suffix in ['.yaml', '.yml']:
            return yaml.safe_load(f)
        elif path.suffix == '.json':
            return json.load(f)
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}")


def generate_schemas(model_file: str, output_dir: Optional[str] = None):
    """Generate Sanity schemas from model file"""
    # Load model
    print(f"📖 Loading content model from {model_file}")
    model = load_model(model_file)

    # Determine output directory
    if output_dir:
        out_path = Path(output_dir)
    else:
        out_path = Path.cwd() / 'schemas'

    out_path.mkdir(parents=True, exist_ok=True)

    # Handle single content type or multiple
    content_types = model.get('contentTypes', [model.get('contentType')])

    if not content_types or not content_types[0]:
        print("❌ No content types found in model file")
        return

    generated_files = []

    for content_type in content_types:
        name = content_type['name']

        # Generate schema
        print(f"🔨 Generating schema for: {name}")
        schema_content = generate_schema_file(content_type)

        # Write to file
        schema_file = out_path / f"{name}.ts"
        with open(schema_file, 'w') as f:
            f.write(schema_content)

        generated_files.append(schema_file)
        print(f"✅ Created: {schema_file}")

    print(f"\n✅ Successfully generated {len(generated_files)} schema file(s)")
    print(f"📁 Output directory: {out_path}")

    # Generate index file suggestion
    print("\n💡 Add to your schema index.ts:")
    for content_type in content_types:
        print(f"   import {content_type['name']} from './{content_type['name']}'")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    model_file = sys.argv[1]
    output_dir = None

    # Parse optional output directory
    if len(sys.argv) > 2 and sys.argv[2] == '--output':
        if len(sys.argv) > 3:
            output_dir = sys.argv[3]
        else:
            print("Error: --output flag requires a directory path")
            sys.exit(1)

    try:
        generate_schemas(model_file, output_dir)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
