---
name: content-modeller
description: Design holistic, scalable content models based on industry best practices from "Designing Connected Content" by Carrie Hane. Generate Sanity schemas, validate against best practices, create TypeScript types, and produce documentation. Use when planning content architecture, designing new content types, implementing Sanity schemas, or reviewing existing content models. Takes an educational approach, explaining trade-offs and helping users make informed decisions.
---

# Content Modeller

## Overview

The Content Modeller skill helps design, implement, and validate content models following industry best practices. Built on principles from Carrie Hane's "Designing Connected Content," this skill provides:

- **Guided content modelling** with structured worksheets and best practice references
- **Schema generation** from content model definitions to Sanity TypeScript schemas
- **Validation** against naming conventions, relationship patterns, and accessibility standards
- **TypeScript type generation** for end-to-end type safety
- **Educational approach** that explains trade-offs and design decisions

Use this skill when:
- Planning content architecture for a new project
- Designing new content types or refactoring existing ones
- Implementing Sanity CMS schemas
- Reviewing content models for best practices
- Generating documentation for content models

## Configuration

This skill can operate in two modes:

### Generic Mode (Default)
Use for any content modelling project, regardless of CMS or platform. Provides general best practices and patterns.

### Sanity Project Mode
Connect to a specific Sanity project for:
- Analyzing existing schemas
- Generating schemas that match project patterns
- Validating against project conventions
- Integration with Sanity CLI tools

**To configure for your Sanity project:**
Set these environment variables or provide when prompted:
```bash
SANITY_PROJECT_ID=your-project-id
SANITY_DATASET=production  # or your dataset name
```

## Content Modelling Workflow

Follow this workflow for designing content models:

### 1. Discovery → 2. Planning → 3. Implementation → 4. Validation → 5. Documentation

```
┌─────────────┐     ┌──────────┐     ┌────────────────┐     ┌──────────┐     ┌──────────────┐
│  Discovery  │────▶│ Planning │────▶│ Implementation │────▶│Validation│────▶│Documentation │
│             │     │          │     │                │     │          │     │              │
│ Requirements│     │ Define   │     │ Generate       │     │ Check    │     │ Create docs  │
│ & Analysis  │     │ Model    │     │ Schemas        │     │ Quality  │     │ & Examples   │
└─────────────┘     └──────────┘     └────────────────┘     └──────────┘     └──────────────┘
```

## Step 1: Discovery Phase

Understand the content ecosystem before designing.

**Key Questions:**
- What content do we need to manage?
- Who creates, edits, and publishes this content?
- Where will content be used? (channels, platforms)
- How do content pieces relate to each other?

**Use the Content Model Worksheet:**
```bash
# Copy the planning worksheet
cp assets/content-model-worksheet.md my-project-planning.md
```

Fill out the Discovery section to document:
- Content types needed
- User roles and workflows
- Channel requirements
- Relationship patterns

**Reference Best Practices:**
Review `references/content-modelling-principles.md` for:
- Content modelling philosophy
- Discovery phase guidance
- Common patterns and anti-patterns

## Step 2: Planning Phase

Design your content model on paper (or worksheet) before implementation.

**For Each Content Type:**

1. **Define Purpose**: What does this content represent?
2. **List Attributes**: What information does it contain?
3. **Map Relationships**: How does it connect to other content?
4. **Apply Naming Conventions**: Ensure consistency

**Decision Trees:**

### Embedded vs Referenced Content
```
Is the content reused elsewhere?
├─ Yes → Use Reference
└─ No → Does it need independent management?
    ├─ Yes → Use Reference
    └─ No → Does lifecycle match parent?
        ├─ Yes → Use Embedded
        └─ No → Use Reference
```

### One-to-Many vs Many-to-Many
```
Can A have multiple B?
├─ Yes → Can B have multiple A?
│   ├─ Yes → Many-to-Many (array of references on both sides)
│   └─ No → One-to-Many (reference on B side)
└─ No → One-to-One (single reference)
```

**Example Planning Process:**

User says: "I need to manage blog posts with authors"

1. Identify content types: `BlogPost`, `Person`
2. Define fields:
   - BlogPost: title, slug, content, author, categories
   - Person: name, slug, bio, image
3. Map relationships:
   - BlogPost → Person (reference, one-to-one)
   - BlogPost → Category (references, many-to-many)
4. Apply naming:
   - Types: PascalCase (`BlogPost`, `Person`)
   - Fields: camelCase (`featuredImage`, `publishedAt`)

**Create Model Definition:**

Write a YAML model file (see `assets/model-example.yaml` for structure):

```yaml
contentType:
  name: blogPost
  title: Blog Post
  type: document

  fields:
    - name: title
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
```

## Step 3: Implementation

Generate Sanity schemas from your model definition.

### Generate Schemas

```bash
python scripts/generate_sanity_schema.py models/blog-post.yaml --output schemas/documents/
```

This creates TypeScript schema files ready for Sanity.

**What's Generated:**
- Complete `defineType()` configuration
- Field definitions with validation
- Preview configuration
- Ordering options
- Proper imports

**Output Example:**
```typescript
import { defineType, defineField } from 'sanity'

export default defineType({
  name: 'blogPost',
  title: 'Blog Post',
  type: 'document',
  fields: [
    defineField({
      name: 'title',
      title: 'Title',
      type: 'string',
      validation: Rule => Rule.required().max(200)
    }),
    // ... more fields
  ]
})
```

### Manual Schema Creation

For complex schemas or custom requirements, use the template:

```bash
cp assets/schema-template.ts schemas/documents/myType.ts
```

Edit the template, replacing placeholders with your content type details.

**Reference Sanity Patterns:**
See `references/sanity-schema-patterns.md` for:
- Field type configurations
- Portable Text patterns
- Reference structures
- Validation patterns
- Asset management
- Custom components

## Step 4: Validation

Validate your content model against best practices.

```bash
python scripts/validate_schema.py models/blog-post.yaml
```

Or validate generated TypeScript schemas:

```bash
python scripts/validate_schema.py schemas/documents/blogPost.ts
```

**What's Checked:**

✅ **Naming Conventions**
- Content types in PascalCase/camelCase
- Fields in camelCase
- Singular form for types
- Specific, not generic names

✅ **Required Fields**
- Documents have title/name
- Content types have slugs
- Images have alt text

✅ **Relationships**
- Appropriate use of references
- Array fields are plural
- Max limits on arrays

✅ **Validation Rules**
- URLs validated
- Slugs required
- Sensitive data validated
- Length limits appropriate

✅ **Documentation**
- Types have titles
- Complex types have descriptions
- Fields have helpful descriptions

**Validation Output:**
```
🔍 Validating content model: models/blog-post.yaml

📋 Validation Results:

⚠️  WARNINGS:
  ⚠️  WARNING [Type: blogPost.excerpt]: Field 'excerpt' should be at least 50 characters for SEO (Rule: VALIDATION_LENGTH)

💡 INFO:
  💡 INFO [Type: blogPost]: Complex type 'blogPost' with 8 fields should have a description (Rule: DOC_DESCRIPTION)

===================================================
Total: 0 errors, 1 warnings, 1 info

✅ Validation passed (info items are suggestions only)
```

**Strict Mode:**
For CI/CD or team standards, use strict mode to treat warnings as errors:

```bash
python scripts/validate_schema.py models/blog-post.yaml --strict
```

## Step 5: Generate TypeScript Types

Create type-safe TypeScript types from your Sanity schemas.

### Using Sanity CLI (Recommended)

```bash
python scripts/generate_typescript_types.py --sanity --project-id your-project-id
```

This runs Sanity's built-in type generation:
```bash
npx sanity typegen generate --project-id your-project-id
```

**Output:** `sanity.types.ts` with full type definitions

**Usage in your app:**
```typescript
import { BlogPost, Person } from './sanity.types'

const post: BlogPost = {
  _type: 'blogPost',
  title: 'My Post',
  author: { _ref: 'person-123', _type: 'reference' },
  // TypeScript ensures all required fields are present
}
```

### Benefits of Generated Types
- End-to-end type safety
- Autocomplete in IDE
- Compile-time error catching
- Refactoring confidence

## Step 6: Documentation

Document your content model for team and future reference.

**What to Document:**

1. **Purpose**: Why does this content type exist?
2. **Use Cases**: When and where is it used?
3. **Field Descriptions**: What each field contains
4. **Relationships**: How types connect
5. **Examples**: Sample documents
6. **Guidelines**: Best practices for editors

**Example Documentation:**

````markdown
# Blog Post Content Type

## Purpose
Represents a blog article with rich content, author attribution, and categorization.

## Use Cases
- Main blog articles on the website
- Featured posts on homepage
- Archive/search results

## Fields

### title (string, required)
The main headline for the blog post.
- Max 200 characters
- Should be compelling and descriptive
- Used in SEO meta title if custom title not provided

### author (reference to Person, required)
The primary author of the post.
- Links to Person document
- Used in byline display
- Author's name and image shown in preview

## Example Document
```json
{
  "_type": "blogPost",
  "title": "5 Tips for Better Content Modelling",
  "slug": { "current": "better-content-modelling-tips" },
  "author": { "_ref": "person-abc123" },
  "publishedAt": "2024-01-15T10:00:00Z",
  "status": "published"
}
```
````

## Common Content Modelling Scenarios

### Scenario 1: Blog with Authors and Categories

**User Request:** "I need a blog with posts, authors, and categories"

**Steps:**
1. Identify types: `BlogPost`, `Person`, `Category`
2. Use worksheet: Plan relationships and fields
3. Create model: Write YAML with all three types
4. Generate: Run schema generator
5. Validate: Check against best practices
6. Implement: Add to Sanity project

**Key Decisions:**
- Author: One-to-many (BlogPost → Person)
- Categories: Many-to-many (BlogPost ↔ Category)
- Rich text: Use Portable Text for content

### Scenario 2: E-commerce Product Catalog

**User Request:** "I need product pages with variants, images, and categories"

**Steps:**
1. Identify types: `Product`, `ProductCategory`, `ProductVariant`
2. Consider: Is variant embedded or separate type?
   - Low complexity → Embedded in Product
   - High complexity → Separate ProductVariant type
3. Plan relationships:
   - Product → ProductCategory (reference)
   - Product → ProductVariant (embedded or array of references)
4. Generate and validate

**Key Decisions:**
- Variants as embedded objects (simpler) vs separate documents (more flexible)
- Multiple images as array in Product
- Pricing at Product level vs Variant level

### Scenario 3: Modular Page Builder

**User Request:** "I need flexible pages built from different section types"

**Steps:**
1. Identify types: `Page`, `HeroSection`, `TextSection`, `GallerySection`, etc.
2. Use modular pattern:
   - Page has array of section references
   - Each section type is its own document or object
3. Consider reusability:
   - Shared sections → Document types with references
   - Page-specific sections → Embedded objects
4. Generate schemas for each section type

**Key Decisions:**
- Document vs object types for sections
- How editors will compose pages
- Preview configuration for better UX

## Best Practices Summary

### Naming
✅ **Do:**
- `BlogPost`, `TeamMember` (PascalCase types)
- `featuredImage`, `publishedAt` (camelCase fields)
- `categories`, `relatedPosts` (plural arrays)

❌ **Don't:**
- `blog-post`, `team_member` (inconsistent casing)
- `img`, `pub` (abbreviations)
- `category` for array field (should be plural)

### Relationships
✅ **Do:**
- Reference reusable content (authors, categories)
- Embed content tied to parent (hero section in page)
- Set max limits on arrays
- Use weak references for optional connections

❌ **Don't:**
- Embed frequently reused content
- Create circular references
- Allow unlimited array growth
- Over-normalize (too many tiny types)

### Validation
✅ **Do:**
- Require essential fields
- Validate format (email, URL)
- Set reasonable length limits
- Include alt text for images

❌ **Don't:**
- Make everything required (consider drafts)
- Skip validation on user input
- Forget accessibility requirements

### Documentation
✅ **Do:**
- Write clear field descriptions
- Include examples
- Document relationships
- Explain purpose and use cases

❌ **Don't:**
- Skip documentation ("it's obvious")
- Use technical jargon only
- Forget to update docs when schema changes

### Sanity-Specific Best Practices

Based on Sanity's official opinionated guide:

✅ **Do:**
- Add icons to all document types (`icon: DocumentIcon`)
- Use string literals for states instead of booleans
  - `status: 'draft' | 'published'` instead of `isPublished: boolean`
- Start with arrays for references that might expand
  - `authors: Reference[]` with `max(1)` instead of `author: Reference`
- Use `groups` (not `fieldsets`) in Sanity v3+
- Add icons to field groups for better UX
- Use `defineQuery` for GROQ queries with SCREAMING_SNAKE_CASE
- Use explicit projections (never `...` spread in production queries)
- Use `defined()` and `coalesce()` in queries for null handling
- Use query `$variables` instead of string interpolation

❌ **Don't:**
- Use boolean fields for document states (limits future expansion)
- Use single references when they might become arrays later
- Use spread operators (`...`) in production GROQ queries
- Interpolate strings in queries (use `$variables` instead)
- Embed Studio in Next.js routes (keep as separate app)

**Learn More:** See the "Sanity Studio Opinionated Best Practices" section in `references/sanity-schema-patterns.md` for detailed explanations and examples.

## Reference Documentation

This skill includes comprehensive reference documentation:

### references/content-modelling-principles.md
**When to read:** Before starting any content modelling project

**Contains:**
- Core modelling philosophy from "Designing Connected Content"
- Discovery and planning process
- Naming conventions
- Relationship patterns
- Reusability strategies
- Common anti-patterns to avoid

**Key sections:**
- Content Modelling Process
- Modeling Phase
- Relationship Modeling
- Naming Conventions
- Content Reusability Patterns
- Schema Organization
- Validation and Data Quality

### references/sanity-schema-patterns.md
**When to read:** When implementing Sanity schemas

**Contains:**
- Sanity-specific configurations
- Field type reference
- Portable Text patterns
- Validation examples
- Asset management
- Performance considerations

**Key sections:**
- Reference Patterns
- Portable Text Patterns
- Validation Patterns
- Field Organization
- Asset Management
- Preview Configuration
- Advanced Patterns

## Scripts and Tools

### scripts/generate_sanity_schema.py
**Purpose:** Convert YAML/JSON content models to Sanity TypeScript schemas

**Usage:**
```bash
python scripts/generate_sanity_schema.py <model-file> --output <directory>
```

**Input:** YAML or JSON model definition
**Output:** TypeScript schema files with full Sanity configuration

**Example:**
```bash
python scripts/generate_sanity_schema.py models/blog-post.yaml --output schemas/documents/
```

### scripts/validate_schema.py
**Purpose:** Validate content models against best practices

**Usage:**
```bash
python scripts/validate_schema.py <file> [--strict]
```

**Checks:**
- Naming conventions
- Required fields
- Relationship patterns
- Validation rules
- Documentation completeness

**Example:**
```bash
python scripts/validate_schema.py models/blog-post.yaml --strict
```

### scripts/generate_typescript_types.py
**Purpose:** Generate TypeScript types from Sanity schemas

**Usage:**
```bash
python scripts/generate_typescript_types.py --sanity --project-id <id>
```

**Wraps:** Sanity CLI type generation
**Output:** sanity.types.ts with complete type definitions

## Assets and Templates

### assets/schema-template.ts
**Purpose:** Boilerplate for manual schema creation

**Usage:**
```bash
cp assets/schema-template.ts schemas/documents/myType.ts
# Edit myType.ts, replacing placeholders
```

**Includes:**
- Complete field examples
- Validation patterns
- Fieldset organization
- Preview configuration
- SEO fields
- Commenting guidance

### assets/content-model-worksheet.md
**Purpose:** Structured planning template

**Usage:**
```bash
cp assets/content-model-worksheet.md planning/my-project.md
# Fill out each section
```

**Sections:**
- Discovery Phase
- Content Type Definition
- Relationship Mapping
- Validation Planning
- Implementation Checklist

### assets/model-example.yaml
**Purpose:** Reference for model file structure

**Usage:** See examples of:
- Single content type definition
- Multiple related types
- Complex relationships
- Field configurations
- All supported field types

## Educational Approach

This skill takes an educational approach rather than prescriptive rules:

### Explaining Trade-offs

When presenting options, explain the pros and cons:

**Example: Embedded vs Referenced**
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

Before recommending a pattern, understand the context:

- "Will this content be reused in multiple places?"
- "How many items do you expect in this array?"
- "Who will be editing this content?"
- "What's your update frequency?"

### Providing Context

Explain *why* certain patterns are recommended:

- "We use references for authors because they're reused across posts"
- "Alt text is required for accessibility and SEO compliance"
- "Slugs should be immutable after publishing to preserve URLs"

### Offering Alternatives

When multiple approaches are valid, present options:

"For product variants, you have two options:

1. **Embedded Objects** (recommended for simple variants)
   - Easier to manage
   - Better for 2-3 variants
   - Used by: [example]

2. **Separate Documents** (for complex variants)
   - More flexible
   - Better for many variants
   - Allows variant-specific media
   - Used by: [example]

Which approach fits your needs better?"

## Integration with Sanity Project

When working with a Sanity project:

### Analyze Existing Schemas

```bash
# List current schemas
Use Sanity MCP tools to query existing document types

# Review patterns
Look for naming conventions, common fields, validation patterns
```

### Match Project Conventions

Generate schemas that follow the project's existing patterns:
- Naming style (camelCase vs PascalCase)
- Field organization (fieldsets usage)
- Validation approach (strict vs flexible)
- Preview configurations

### Validate Against Project Standards

Use project-specific validation rules:
- Required fields based on workflow
- Relationship patterns already established
- Performance considerations for scale

## Troubleshooting

### Schema Generation Issues

**Problem:** Generated schema has incorrect field types
**Solution:** Check YAML field type names match Sanity types exactly

**Problem:** References not working
**Solution:** Ensure "to" field specifies correct content type names

### Validation Errors

**Problem:** Too many warnings
**Solution:** Use `--strict` flag sparingly, or address warnings incrementally

**Problem:** False positives
**Solution:** Validation rules can be customized for project needs

### Type Generation Issues

**Problem:** Types not generated
**Solution:** Ensure Sanity CLI is installed: `npm install -g sanity`

**Problem:** Types out of sync
**Solution:** Run type generation after every schema change

## Summary Checklist

Before finalizing a content model:

- [ ] Discovery phase completed (requirements understood)
- [ ] Content types have clear, single purposes
- [ ] Fields are atomic and purposeful
- [ ] Relationships correctly modeled (embedded vs referenced)
- [ ] Naming conventions are consistent
- [ ] Content is modular and reusable where appropriate
- [ ] Schema is well-organized and logical
- [ ] Appropriate validations in place
- [ ] Accessibility requirements met (alt text, etc.)
- [ ] Schema is documented with examples
- [ ] Common anti-patterns avoided
- [ ] Validation passes (or warnings acknowledged)
- [ ] TypeScript types generated
- [ ] Team trained on content model

## Getting Help

When using this skill:

1. **Start with references:** Check the reference docs for guidance
2. **Use worksheets:** Plan before implementing
3. **Validate early:** Run validation during planning, not just after
4. **Ask questions:** The skill will help explain trade-offs
5. **Iterate:** Content models evolve - validate and refine regularly

**Key Resources:**
- Book: "Designing Connected Content" by Carrie Hane
- Sanity Docs: https://www.sanity.io/docs
- This skill's references for detailed patterns and principles

## Example Session

**User:** "I need to create a content model for a news website with articles, authors, and topics"

**Assistant using this skill:**

Let me help you design a content model for your news website. I'll use the content modelling skill to guide us through best practices.

First, let's do a quick discovery:
- Articles: Main content pieces
- Authors: People writing articles
- Topics: Categories/subject areas for articles

**Key relationships to consider:**
- Article → Author: One-to-many (one author per article, or many-to-many if co-authoring?)
- Article → Topics: Many-to-many (articles can have multiple topics)

Let me create a worksheet for detailed planning:
```bash
cp assets/content-model-worksheet.md planning/news-site.md
```

Based on best practices from "Designing Connected Content", I recommend:

**Content Types:**
1. **Article** (main content)
   - title, slug, body (Portable Text), excerpt
   - author (reference to Person)
   - topics (array of references to Topic)
   - publishedAt, status
   - featuredImage with required alt text

2. **Person** (authors)
   - name, slug, bio, image
   - email, social links
   - reusable across articles

3. **Topic** (categories)
   - title, slug, description
   - reusable, many-to-many with articles

Would you like me to:
1. Generate the YAML model definition
2. Create Sanity schemas
3. Set up validation
4. Generate TypeScript types

[Continues with implementation...]

---

**This skill empowers you to design content models that are modular, scalable, and follow industry best practices, with an educational approach that helps you understand the "why" behind each decision.**
