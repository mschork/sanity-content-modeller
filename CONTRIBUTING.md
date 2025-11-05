# Contributing to Sanity Content Modeller

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for everyone.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected behavior vs actual behavior
- Your environment (OS, Python version, etc.)
- Any relevant error messages or logs

### Suggesting Features

Feature requests are welcome! Please create an issue describing:
- The problem you're trying to solve
- Your proposed solution
- Any alternative solutions you've considered
- Examples of how it would be used

### Contributing Code

1. **Fork the repository**
   ```bash
   gh repo fork yourusername/sanity-content-modeller --clone
   cd sanity-content-modeller
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clear, concise code
   - Follow existing code style
   - Add comments for complex logic
   - Update documentation if needed

4. **Test your changes**
   - Ensure scripts still run correctly
   - Test validation rules work as expected
   - Verify generated schemas are valid

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add feature: description of your changes"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Use a clear title describing the change
   - Reference any related issues
   - Describe what your PR does and why
   - Include examples if applicable

## Development Setup

### Requirements

- Python 3.8 or higher
- Node.js 16+ (for Sanity integration)
- Git

### Setup Instructions

```bash
# Clone your fork
git clone https://github.com/yourusername/sanity-content-modeller.git
cd sanity-content-modeller

# Install Python dependencies
pip install -r requirements.txt

# Test scripts work
python scripts/validate_schema.py --help
```

## Code Style Guidelines

### Python
- Follow PEP 8 style guide
- Use descriptive variable names
- Add docstrings to functions
- Keep functions focused and single-purpose

### TypeScript
- Use TypeScript strict mode
- Follow Sanity schema conventions
- Use `defineType` and `defineField` helpers
- Add JSDoc comments for complex types

### Documentation
- Use clear, simple language
- Include examples for complex concepts
- Explain the "why" not just the "how"
- Keep README and SKILL.md in sync

## Types of Contributions

We welcome various types of contributions:

### 🐛 Bug Fixes
- Fix validation rule errors
- Correct schema generation issues
- Resolve documentation inconsistencies

### ✨ Features
- New validation rules
- Additional schema patterns
- Improved generation scripts
- Better error messages

### 📖 Documentation
- Clarify existing documentation
- Add examples and use cases
- Create tutorials or guides
- Improve inline code comments

### 🧪 Testing
- Add test cases for scripts
- Validate against different schemas
- Test edge cases and error handling

### 🎨 Assets & Templates
- New schema templates
- Additional worksheet templates
- Example content models
- Visual diagrams or flowcharts

## Validation Rules

When adding or modifying validation rules:

1. **Document the rule**
   - What does it check?
   - Why is it important?
   - When should it apply?

2. **Provide examples**
   - Valid cases
   - Invalid cases
   - Edge cases

3. **Set appropriate severity**
   - ERROR: Must be fixed
   - WARNING: Should be addressed
   - INFO: Suggestions only

4. **Test thoroughly**
   - Test against various schema types
   - Verify false positives don't occur
   - Ensure helpful error messages

## Schema Generation

When improving schema generation:

1. **Support all Sanity field types**
2. **Generate valid TypeScript**
3. **Include proper imports**
4. **Add helpful comments**
5. **Configure sensible defaults**

## Documentation Standards

### README.md
- Keep concise and scannable
- Update feature list if adding capabilities
- Include new scenarios if applicable
- Maintain consistent formatting

### SKILL.md
- Comprehensive but organized
- Include code examples
- Explain trade-offs and decisions
- Link to reference docs

### Reference Docs
- `content-modelling-principles.md` - Theory and philosophy
- `sanity-schema-patterns.md` - Practical Sanity patterns

## Pull Request Process

1. **Review Checklist**
   - [ ] Code follows style guidelines
   - [ ] Documentation is updated
   - [ ] Scripts tested and working
   - [ ] No unnecessary files included
   - [ ] Commit messages are clear

2. **PR Review**
   - Maintainers will review within 1-2 weeks
   - May request changes or clarification
   - Be open to feedback and discussion

3. **Merging**
   - PRs merged by maintainers
   - Usually squash-merged for clean history
   - Credit given in commit message

## Questions?

If you have questions about contributing:
- Check existing issues and discussions
- Create a new discussion for general questions
- Create an issue for specific problems

## License

By contributing, you agree that your contributions will be licensed under the GPL-3.0 License.

---

Thank you for contributing to Sanity Content Modeller! 🎉
