# Content Modelling Principles

This reference document outlines core content modelling principles based on industry best practices, particularly drawing from Carrie Hane's "Designing Connected Content" methodology.

## Core Philosophy

Content modelling is about creating structured, reusable, and maintainable content that can be used across multiple channels and contexts. The goal is to design content that is:

- **Modular**: Broken into discrete, reusable components
- **Structured**: Organized with clear relationships and hierarchies
- **Semantic**: Meaningful and descriptive of what the content represents
- **Scalable**: Can grow and adapt as needs evolve
- **Channel-agnostic**: Not tied to a specific presentation or platform

## The Content Modelling Process

### 1. Discovery Phase

**Understand the Content Ecosystem**
- Identify all content types needed
- Understand user needs and mental models
- Map content workflows and stakeholders
- Analyze existing content patterns

**Key Questions to Ask:**
- What content do we need to manage?
- Who creates, edits, and publishes this content?
- Where will this content be used?
- How do different content pieces relate to each other?
- What attributes does each content type have?

### 2. Modeling Phase

**Design Content Types (Entities)**

Each content type should represent a distinct concept or thing. Follow these principles:

**Single Responsibility**: Each content type should have one clear purpose
- ❌ Bad: A "Page" type that can be homepage, about page, or product page
- ✅ Good: Separate types for "HomePage", "AboutPage", "ProductPage"

**Appropriate Granularity**: Balance between too generic and too specific
- ❌ Too Generic: "Content" type for everything
- ❌ Too Specific: "RedShirtProduct", "BlueShirtProduct"
- ✅ Right Level: "Product" type with color as an attribute

**Define Clear Attributes**

Each attribute (field) should be:
- **Atomic**: Contains a single piece of information
- **Purposeful**: Has a clear reason to exist
- **Properly typed**: Uses the most appropriate data type

### 3. Relationship Modeling

**Types of Relationships**

**One-to-Many (Parent-Child)**
- Example: Author → Articles
- Implementation: Reference field on the "many" side
- Trade-off: Easy to query children, harder to query from parent

**Many-to-Many (Cross-Reference)**
- Example: Articles ↔ Tags
- Implementation: Array of references on either or both sides
- Trade-off: Flexible but can be harder to manage

**One-to-One (Extension/Specialization)**
- Example: User → UserProfile
- Implementation: Single reference or embedded content
- Trade-off: Simple but may indicate poor modeling if overused

**Embedded vs Referenced Content**

**Use Embedded Content When:**
- Content is not reused elsewhere
- Content is tightly coupled to parent
- Content lifecycle matches parent
- Example: Hero section in a landing page

**Use Referenced Content When:**
- Content is reused in multiple places
- Content needs independent management
- Content should be updated separately
- Example: Author information across articles

## Naming Conventions

Consistent naming is crucial for maintainability and team collaboration.

### Content Type Names

**Use PascalCase for type names**
- ✅ `BlogPost`, `ProductPage`, `TeamMember`
- ❌ `blog-post`, `product_page`, `teammember`

**Use descriptive, specific names**
- ✅ `PressRelease`, `CustomerTestimonial`, `NavigationMenu`
- ❌ `Post`, `Content`, `Item`

**Use singular form**
- ✅ `Article` (not `Articles`)
- ✅ `Category` (not `Categories`)

### Field Names

**Use camelCase for field names**
- ✅ `firstName`, `publishedDate`, `heroImage`
- ❌ `FirstName`, `published_date`, `hero-image`

**Be descriptive and specific**
- ✅ `mainCallToAction`, `featuredProducts`, `authorBiography`
- ❌ `cta`, `products`, `bio`

**Avoid abbreviations unless universally understood**
- ✅ `url`, `seo`, `html` (widely understood)
- ❌ `desc` (use `description`), `txt` (use `text`)

### Relationship Field Names

**Name fields based on what they contain, not the type**
- ✅ `author` (references Person type)
- ✅ `categories` (references Category type)
- ❌ `personReference`, `categoryArray`

**Use plural for arrays, singular for single references**
- ✅ `tags` (array), `primaryCategory` (single)
- ❌ `tag` (when it's an array)

## Content Reusability Patterns

### Shared Content Components

**Identify Reusable Patterns**
- Hero sections
- Call-to-action blocks
- Media galleries
- Quote blocks
- Team member cards

**Design for Reuse**
```
Example: Call-to-Action Component
- title (string)
- description (text)
- buttonText (string)
- buttonLink (reference to Page or external URL)
- style (enum: primary, secondary, outline)
```

### Content Libraries

**Build Libraries of Common Elements**
- Buttons and CTAs
- Social media links
- Contact information
- Legal text (terms, privacy)
- Branding elements

**Benefits:**
- Update once, reflect everywhere
- Maintain consistency
- Reduce content duplication
- Easier governance

### Modular Content Assembly

**Compose Complex Pages from Modules**

Instead of: One monolithic "Page" type with all possible fields

Use: A flexible composition of modules
```
Page
- title
- slug
- sections (array of module references)
  → HeroModule
  → ContentModule
  → GalleryModule
  → CTAModule
```

**Trade-offs:**
- ✅ Flexibility: Easy to add new module types
- ✅ Reusability: Modules can be shared across pages
- ⚠️ Complexity: More types to manage
- ⚠️ Governance: Need clear guidelines for module usage

## Schema Organization

### Logical Grouping

**Group Related Content Types**
- Marketing content (Landing Pages, Campaigns, CTAs)
- Editorial content (Articles, Blog Posts, Case Studies)
- Product content (Products, Categories, Specifications)
- Configuration (Settings, Navigation, Footer)
- Shared components (Buttons, Images, Videos)

### Hierarchical Structures

**Create Clear Hierarchies**
```
Site
└── Navigation
    └── NavigationItem
        └── NavigationLink

Blog
└── BlogCategory
    └── BlogPost
        └── Author
```

### Common Base Types

**Define Shared Attributes**

For content that shares common attributes, consider base types:

```
Base: Content
- title
- slug
- publishedDate
- seoMetadata

Extended: BlogPost (extends Content)
- author
- categories
- content

Extended: ProductPage (extends Content)
- price
- images
- specifications
```

**Note:** Sanity doesn't have true inheritance, but you can use:
- Shared field definitions
- Common validation functions
- Mixins or field groups

## Validation and Data Quality

### Required Fields

**Be thoughtful about required fields:**
- Content creators may save drafts
- Not all fields may be available initially
- Consider workflow stages

**Pattern: Required for Publishing**
```
Make fields required in validation only when status is "published"
Otherwise allow drafts with incomplete data
```

### Field Validation

**Validate Data at Entry Time**
- Format: Email addresses, URLs, phone numbers
- Range: Numbers within acceptable bounds
- Length: Min/max character counts
- Pattern: Slugs, usernames, SKUs

**Examples:**
```
slug:
- Pattern: lowercase, hyphens, no special chars
- Unique within content type

email:
- Format: Valid email format
- Optional: Domain validation

publishDate:
- Must be in the past or within 30 days of future
```

### Referential Integrity

**Ensure References Are Valid**
- Reference fields point to existing documents
- Weak references vs strong references
- Handling deleted referenced documents

**Trade-offs:**
- Strong references: Prevent deletion of referenced docs (safer but less flexible)
- Weak references: Allow deletions but may leave broken links

## Performance Considerations

### Query Performance

**Design for Common Queries**
- Index frequently queried fields
- Avoid deeply nested references in common queries
- Consider denormalization for performance

**Example:**
Instead of always querying through references:
```
Article → Author → AuthorInfo
```

Consider storing commonly needed author data directly:
```
Article
- authorName (denormalized from Author)
- authorReference (for full data when needed)
```

**Trade-off:**
- ✅ Faster queries
- ⚠️ Data duplication
- ⚠️ Need update strategy when author info changes

### Content Size

**Be Mindful of Document Size**
- Avoid very large arrays in single documents
- Consider pagination for large lists
- Split large text fields if independent

**Guideline:** If a document regularly exceeds 1000 items in an array, consider a separate content type with references.

## Internationalization (i18n)

### Translation Strategy

**Field-Level Translation (Recommended for Sanity)**
```
title: {
  en: "Welcome",
  de: "Willkommen",
  es: "Bienvenido"
}
```

**Document-Level Translation**
```
Document: article-welcome-en
Document: article-welcome-de
Document: article-welcome-es
```

**Trade-offs:**
- Field-level: Easier to manage, better for small amounts of content
- Document-level: Better for large content, easier to assign translators

### Localizable vs Non-Localizable

**Consider what needs translation:**
- ✅ Localizable: Text, images with text, videos with narration
- ❌ Non-localizable: Dates, numbers, product IDs, system values

## Versioning and History

### Change Tracking

**Track Important Changes**
- Created date and author
- Last modified date and author
- Publication status history
- Major version numbers

### Draft and Published States

**Manage Content Lifecycle**
```
Status: draft | review | scheduled | published | archived

Draft: Work in progress
Review: Ready for approval
Scheduled: Approved, pending publish date
Published: Live content
Archived: No longer active but preserved
```

## Documentation

### Content Model Documentation

**Document Your Decisions**
- Purpose of each content type
- When to use each type
- Field descriptions and expectations
- Relationship rationale
- Example use cases

**Keep Documentation Close to Code**
- Use schema descriptions
- Add comments in schema files
- Create README for content model

### Examples and Patterns

**Provide Concrete Examples**
```
Example: BlogPost

Title: "5 Tips for Better Content Modelling"
Slug: "better-content-modelling-tips"
Author: Reference to "Carrie Hane"
Categories: ["Content Strategy", "Information Architecture"]
Tags: ["modelling", "best practices", "cms"]
PublishedDate: "2024-01-15"
Status: "published"
Content: [Portable Text with sections, images, quotes]
```

## Common Anti-Patterns to Avoid

### 1. The "God Object"
**Problem:** One content type with 50+ fields trying to serve all purposes
**Solution:** Break into multiple specialized types

### 2. Over-Normalization
**Problem:** Too many tiny content types, everything is a reference
**Solution:** Embed content that won't be reused

### 3. Under-Normalization
**Problem:** Duplicating content, no single source of truth
**Solution:** Extract reusable content into referenced types

### 4. Magic Strings
**Problem:** Using arbitrary strings for types/categories/status
**Solution:** Use enums or reference documents

### 5. Unclear Relationships
**Problem:** Hard to understand how content connects
**Solution:** Clear naming, documentation, and examples

### 6. Presentation-Driven Modeling
**Problem:** Content types mirror UI components (e.g., "ThreeColumnLayout")
**Solution:** Model the content semantically, not how it's displayed

## Summary Checklist

When designing a content model, ask:

- [ ] Does each content type have a single, clear purpose?
- [ ] Are fields atomic and purposeful?
- [ ] Are relationships modeled correctly (embedded vs referenced)?
- [ ] Are naming conventions consistent?
- [ ] Is content modular and reusable?
- [ ] Is the schema well-organized and logical?
- [ ] Are there appropriate validations?
- [ ] Is the model documented with examples?
- [ ] Have you avoided common anti-patterns?
- [ ] Can the model scale as content grows?

## Resources

- **Book**: "Designing Connected Content" by Carrie Hane
- **Principle**: Content should be structured for reuse across channels
- **Focus**: Design for future flexibility, not just current needs

