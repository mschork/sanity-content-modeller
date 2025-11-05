# Sanity Content Modeller

A comprehensive skill for designing, implementing, and validating content models following industry best practices. Built on principles from Carrie Hane's "Designing Connected Content," this tool provides guided content modelling with automated schema generation and validation.

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)

## ✨ Features

- 📋 **Guided Content Modelling** - Structured worksheets and best practice references
- 🔧 **Schema Generation** - Convert content models to Sanity TypeScript schemas
- ✅ **Validation** - Check against naming conventions, relationships, and accessibility
- 🔍 **TypeScript Types** - Generate type-safe definitions for end-to-end safety
- 📚 **Educational Approach** - Explains trade-offs and helps you make informed decisions

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/mschork/sanity-content-modeller.git
cd sanity-content-modeller

# Install Python dependencies (optional, for scripts)
pip install -r requirements.txt
```

### Basic Usage

1. **Plan Your Content Model**
   ```bash
   cp assets/content-model-worksheet.md planning/my-project.md
   # Fill out the worksheet
   ```

2. **Generate Sanity Schemas**
   ```bash
   python scripts/generate_sanity_schema.py models/your-model.yaml --output schemas/
   ```

3. **Validate Against Best Practices**
   ```bash
   python scripts/validate_schema.py models/your-model.yaml
   ```

4. **Generate TypeScript Types**
   ```bash
   python scripts/generate_typescript_types.py --sanity --project-id your-project-id
   ```

## 📖 Documentation

### Core Documentation
- **[SKILL.md](./SKILL.md)** - Complete skill documentation with workflow, examples, and troubleshooting
- **[Content Modelling Principles](./references/content-modelling-principles.md)** - Philosophy and best practices
- **[Sanity Schema Patterns](./references/sanity-schema-patterns.md)** - Sanity-specific configurations

### Quick Links
- [Content Modelling Workflow](#workflow)
- [Common Scenarios](#common-scenarios)
- [Best Practices Summary](#best-practices)
- [Scripts Reference](#scripts)

## 🔄 Workflow

The content modelling process follows five phases:

```
Discovery → Planning → Implementation → Validation → Documentation
```

### 1. Discovery Phase
Understand your content ecosystem:
- What content needs managing?
- Who creates, edits, and publishes?
- Where will content be used?
- How do pieces relate to each other?

**Tool:** `assets/content-model-worksheet.md`

### 2. Planning Phase
Design your content model:
- Define content types and their purpose
- List attributes for each type
- Map relationships between types
- Apply naming conventions

**Reference:** `references/content-modelling-principles.md`

### 3. Implementation
Generate Sanity schemas:
```bash
python scripts/generate_sanity_schema.py models/blog-post.yaml --output schemas/documents/
```

**Reference:** `references/sanity-schema-patterns.md`

### 4. Validation
Check against best practices:
```bash
python scripts/validate_schema.py models/blog-post.yaml
```

**Validates:**
- ✅ Naming conventions
- ✅ Required fields
- ✅ Relationships
- ✅ Validation rules
- ✅ Documentation

### 5. Documentation
Document your model for the team:
- Purpose and use cases
- Field descriptions
- Relationship diagrams
- Examples
- Editor guidelines

## 🎯 Common Scenarios

### Blog with Authors and Categories

**What You Need:**
- Blog posts with rich content
- Author attribution
- Category organization

**Content Types:**
1. `BlogPost` - Main articles
2. `Person` - Authors (reusable)
3. `Category` - Topics (many-to-many)

**Relationships:**
- BlogPost → Person (one-to-many)
- BlogPost ↔ Category (many-to-many)

[See full example in SKILL.md](./SKILL.md#scenario-1-blog-with-authors-and-categories)

### E-commerce Product Catalog

**What You Need:**
- Product pages with variants
- Multiple images
- Category organization

**Content Types:**
1. `Product` - Main product info
2. `ProductCategory` - Organization
3. `ProductVariant` - Size, color, etc. (embedded or separate)

[See full example in SKILL.md](./SKILL.md#scenario-2-e-commerce-product-catalog)

### Modular Page Builder

**What You Need:**
- Flexible page composition
- Reusable sections
- Different section types

**Content Types:**
1. `Page` - Container
2. `HeroSection`, `TextSection`, etc. - Modules

[See full example in SKILL.md](./SKILL.md#scenario-3-modular-page-builder)

## 📋 Best Practices

### Naming Conventions

✅ **Do:**
```typescript
// PascalCase for types
type BlogPost = { ... }
type TeamMember = { ... }

// camelCase for fields
featuredImage: Image
publishedAt: Date

// Plural for arrays
categories: Category[]
relatedPosts: Reference[]
```

❌ **Don't:**
```typescript
// Inconsistent casing
type blog-post = { ... }
type team_member = { ... }

// Abbreviations
img: Image
pub: Date

// Singular for arrays
category: Category[]  // Should be plural
```

### Relationships

**Embedded vs Referenced:**

Use **References** when:
- Content is reused across documents
- Content needs independent management
- Content has its own lifecycle

Use **Embedded** when:
- Content is specific to parent
- Content lifecycle matches parent
- Content won't be reused

**Example:**
```typescript
// Author is reused → Reference
author: Reference<Person>

// Hero section is page-specific → Embedded
hero: {
  title: string
  image: Image
}
```

### Validation

✅ **Do:**
- Require essential fields
- Validate format (email, URL)
- Set reasonable length limits
- Include alt text for images

❌ **Don't:**
- Make everything required
- Skip validation on user input
- Forget accessibility requirements

## 🛠️ Scripts

### generate_sanity_schema.py

Convert YAML/JSON models to Sanity TypeScript schemas.

```bash
python scripts/generate_sanity_schema.py <model-file> --output <directory>
```

**Input:** YAML or JSON model definition
**Output:** TypeScript schema files

### validate_schema.py

Validate content models against best practices.

```bash
python scripts/validate_schema.py <file> [--strict]
```

**Checks:** Naming, fields, relationships, validation, documentation

### generate_typescript_types.py

Generate TypeScript types from Sanity schemas.

```bash
python scripts/generate_typescript_types.py --sanity --project-id <id>
```

**Output:** `sanity.types.ts` with full type definitions

## 📦 What's Included

```
sanity-content-modeller/
├── README.md                                    # This file
├── SKILL.md                                     # Complete documentation
├── LICENSE                                      # GPL-3.0 license
├── requirements.txt                             # Python dependencies
├── references/
│   ├── content-modelling-principles.md          # Core philosophy
│   └── sanity-schema-patterns.md                # Sanity patterns
├── scripts/
│   ├── generate_sanity_schema.py                # Schema generator
│   ├── validate_schema.py                       # Validator
│   └── generate_typescript_types.py             # Type generator
└── assets/
    ├── schema-template.ts                       # Manual schema template
    └── content-model-worksheet.md               # Planning worksheet
```

## 🎓 Educational Approach

This tool takes an educational approach rather than prescriptive rules:

### Explaining Trade-offs

When presenting options, we explain pros and cons:

```
Embedded Content:
✅ Simpler queries
✅ Content lifecycle tied to parent
⚠️ Cannot be reused
⚠️ Harder to manage independently

Referenced Content:
✅ Reusable across documents
✅ Independent management
✅ Single source of truth
⚠️ More complex queries
⚠️ Additional relationship management
```

### Asking Clarifying Questions

- "Will this content be reused in multiple places?"
- "How many items do you expect in this array?"
- "Who will be editing this content?"
- "What's your update frequency?"

### Providing Context

- "We use references for authors because they're reused across posts"
- "Alt text is required for accessibility and SEO compliance"
- "Slugs should be immutable after publishing to preserve URLs"

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

### Ways to Contribute

- 🐛 Report bugs or issues
- 💡 Suggest new features or improvements
- 📖 Improve documentation
- 🔧 Add validation rules
- 📝 Share examples and use cases

## 📚 Resources

- **Book:** ["Designing Connected Content" by Carrie Hane](https://www.designingconnectedcontent.com/)
- **Sanity Docs:** [https://www.sanity.io/docs](https://www.sanity.io/docs)
- **GROQ Query Language:** [https://www.sanity.io/docs/groq](https://www.sanity.io/docs/groq)

## 📄 License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Carrie Hane** - For "Designing Connected Content" and content modelling philosophy
- **Sanity.io** - For the excellent CMS and comprehensive documentation
- The content modelling community for best practices and patterns

## 📧 Support

- 📖 Check the [documentation](./SKILL.md)
- 🐛 [Open an issue](https://github.com/mschork/sanity-content-modeller/issues)
- 💬 Start a [discussion](https://github.com/mschork/sanity-content-modeller/discussions)

---

**Built with ❤️ for the content modelling community**
