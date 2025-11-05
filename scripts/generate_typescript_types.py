#!/usr/bin/env python3
"""
TypeScript Types Generator Helper

This script provides instructions and utilities for generating TypeScript types
from Sanity schemas.

Sanity provides built-in type generation. This script helps automate the process
and provides additional utilities.

Usage:
    # For Sanity schemas (recommended - uses Sanity CLI):
    generate_typescript_types.py --sanity --project-id <project-id>

    # For custom content models:
    generate_typescript_types.py --model <model-file.yaml>

Examples:
    # Generate types from Sanity project
    generate_typescript_types.py --sanity --project-id abc123xyz

    # Generate types from local model
    generate_typescript_types.py --model models/blog-post.yaml
"""

import sys
import subprocess
from pathlib import Path


def generate_sanity_types(project_id: str):
    """Generate types using Sanity CLI"""
    print("🔨 Generating TypeScript types from Sanity schemas...")
    print(f"📡 Project ID: {project_id}")
    print()

    # Check if sanity CLI is available
    try:
        result = subprocess.run(
            ['npx', 'sanity', '--version'],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            print("❌ Sanity CLI not found. Please install it:")
            print("   npm install -g sanity")
            return False

    except FileNotFoundError:
        print("❌ npm/npx not found. Please install Node.js")
        return False

    # Generate types command
    cmd = [
        'npx',
        'sanity',
        'typegen',
        'generate',
        '--project-id', project_id
    ]

    print("🚀 Running:", ' '.join(cmd))
    print()

    result = subprocess.run(cmd)

    if result.returncode == 0:
        print()
        print("✅ TypeScript types generated successfully!")
        print()
        print("💡 Types are typically saved to:")
        print("   - sanity.types.ts (Sanity v3+)")
        print("   - types/schema.ts (older projects)")
        print()
        print("📖 Usage in your app:")
        print("   import { BlogPost, Page } from './sanity.types'")
        return True
    else:
        print()
        print("❌ Type generation failed. Check the error messages above.")
        return False


def generate_from_model(model_file: str):
    """Generate basic TypeScript types from content model"""
    print("🔨 Generating TypeScript types from content model...")
    print(f"📖 Model file: {model_file}")
    print()

    print("⚠️  Note: For Sanity projects, use the --sanity flag for full type generation.")
    print("   This mode generates basic types from your model definition.")
    print()

    # TODO: Implement basic type generation from YAML model
    print("📝 Basic type generation from models not yet implemented.")
    print("   Use the Sanity CLI method (--sanity) for complete types.")
    print()
    print("💡 Alternative: Generate schemas first, then use Sanity CLI:")
    print(f"   1. python generate_sanity_schema.py {model_file}")
    print("   2. python generate_typescript_types.py --sanity --project-id <id>")


def print_usage():
    """Print usage instructions"""
    print(__doc__)
    print()
    print("📚 Additional Resources:")
    print()
    print("Sanity Type Generation:")
    print("  https://www.sanity.io/docs/sanity-typegen")
    print()
    print("Manual Setup:")
    print("  1. Install: npm install --save-dev sanity-codegen")
    print("  2. Run: npx sanity-codegen")
    print("  3. Import: import { BlogPost } from './schema.types'")


def main():
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)

    args = sys.argv[1:]

    # Check for --sanity flag
    if '--sanity' in args:
        sanity_idx = args.index('--sanity')

        # Check for project ID
        if '--project-id' in args:
            pid_idx = args.index('--project-id')
            if pid_idx + 1 < len(args):
                project_id = args[pid_idx + 1]
                success = generate_sanity_types(project_id)
                sys.exit(0 if success else 1)
            else:
                print("❌ Error: --project-id requires a value")
                sys.exit(1)
        else:
            print("❌ Error: --project-id is required with --sanity")
            print()
            print("Usage: generate_typescript_types.py --sanity --project-id <project-id>")
            sys.exit(1)

    # Check for --model flag
    elif '--model' in args:
        model_idx = args.index('--model')
        if model_idx + 1 < len(args):
            model_file = args[model_idx + 1]
            generate_from_model(model_file)
        else:
            print("❌ Error: --model requires a file path")
            sys.exit(1)

    else:
        print("❌ Error: Please specify --sanity or --model")
        print()
        print_usage()
        sys.exit(1)


if __name__ == "__main__":
    main()
