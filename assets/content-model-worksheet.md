# Content Model Worksheet

Use this worksheet to plan your content model before implementation. This structured approach follows best practices from "Designing Connected Content" by Carrie Hane.

## Project Information

**Project Name**: _____________________
**Date**: _____________________
**Modeler**: _____________________

## Discovery Phase

### 1. Content Ecosystem

**What content do we need to manage?**

-
-
-

**Who creates/edits/publishes this content?**

-
-
-

**Where will this content be used?** (channels, platforms)

-
-
-

**How do different content pieces relate to each other?**

-
-
-

## Content Type Definition

### Content Type: [Name]

**Purpose**: What does this content type represent?

_____________________________________________

**Use Cases**: When and where is this content type used?

-
-
-

### Fields

For each field, consider:
- Is it atomic? (single piece of information)
- Is it purposeful? (clear reason to exist)
- Is it properly typed? (appropriate data type)

| Field Name | Type | Required? | Description | Validation Rules | Notes |
|------------|------|-----------|-------------|------------------|-------|
| title | string | Yes | Main title | Max 200 chars | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |

### Relationships

**What does this content type reference?**

| Relationship | Type | Target | Cardinality | Notes |
|--------------|------|--------|-------------|-------|
| author | Reference | Person | One | Primary author |
| | | | | |
| | | | | |

**What references this content type?**

| Referenced By | Relationship Type | Notes |
|---------------|-------------------|-------|
| | | |
| | | |

### Content Reusability

**Are there reusable components within this content type?**

-
-
-

**Could parts of this content be used elsewhere?**

-
-
-

## Embedded vs Referenced Decision Tree

For each relationship, ask:

1. **Is this content reused elsewhere?**
   - Yes → Use Reference
   - No → Continue to 2

2. **Does this content need independent management?**
   - Yes → Use Reference
   - No → Continue to 3

3. **Does this content lifecycle match the parent?**
   - Yes → Use Embedded
   - No → Use Reference

**Decisions:**

| Field | Embedded or Referenced? | Rationale |
|-------|------------------------|-----------|
| | | |
| | | |

## Naming Conventions Checklist

- [ ] Content type name is PascalCase or camelCase
- [ ] Content type name is singular
- [ ] Content type name is specific (not generic like "Content" or "Item")
- [ ] Field names are camelCase
- [ ] Field names are descriptive (no abbreviations)
- [ ] Array fields are plural
- [ ] Single reference fields are singular

## Validation Requirements

**What fields must be required?**

-
-
-

**What fields should have format validation?**

| Field | Validation | Rule |
|-------|------------|------|
| email | Format | Valid email format |
| | | |
| | | |

**What fields should have length limits?**

| Field | Min | Max | Reason |
|-------|-----|-----|--------|
| title | - | 200 | SEO best practice |
| | | | |
| | | | |

## Accessibility Requirements

**Images**
- [ ] All image fields include alt text field
- [ ] Alt text is required

**Links**
- [ ] External links include proper protocols
- [ ] Link text is descriptive

**Rich Text**
- [ ] Heading hierarchy is logical
- [ ] Lists use proper markup

## SEO Considerations

**What content needs SEO metadata?**

- [ ] Meta title field
- [ ] Meta description field
- [ ] Open Graph image
- [ ] Structured data support

**Title and Description Guidelines:**

- Meta title: Max 60 characters
- Meta description: Max 160 characters
- Include target keywords naturally

## Preview Configuration

**What should appear in the content list?**

- **Title**: _____________________
- **Subtitle**: _____________________
- **Media**: _____________________
- **Additional Info**: _____________________

## Content Organization

**How should this content be grouped/categorized?**

-
-
-

**What sorting options make sense?**

-
-
-

## Workflow & Lifecycle

**What statuses does this content have?**

- [ ] Draft
- [ ] In Review
- [ ] Scheduled
- [ ] Published
- [ ] Archived
- [ ] Custom: _____________________

**Who can perform each action?**

| Action | Role(s) |
|--------|---------|
| Create | |
| Edit | |
| Review | |
| Publish | |
| Archive | |

## Performance Considerations

**Expected volume:**

- Total documents: _____________________
- Growth rate: _____________________
- Queries per page: _____________________

**Query patterns:**

Most common queries:
1.
2.
3.

**Optimization needs:**

- [ ] Index certain fields
- [ ] Denormalize frequently accessed data
- [ ] Implement caching
- [ ] Paginate large lists

## Documentation

**Description for editors:**

_____________________________________________
_____________________________________________

**Example use case:**

_____________________________________________
_____________________________________________

**Common mistakes to avoid:**

-
-
-

## Review Checklist

Before finalizing this content model:

### Structure
- [ ] Each content type has a single, clear purpose
- [ ] Fields are atomic and purposeful
- [ ] Relationships are modeled correctly (embedded vs referenced)
- [ ] Naming conventions are consistent

### Reusability
- [ ] Content is modular and reusable where appropriate
- [ ] Common elements are abstracted into shared components
- [ ] Duplication is avoided

### Maintainability
- [ ] Schema is well-organized and logical
- [ ] Appropriate validations are in place
- [ ] Schema is documented with clear descriptions
- [ ] Examples are provided

### Scalability
- [ ] Model can grow as content grows
- [ ] Query patterns are efficient
- [ ] No obvious performance bottlenecks

### Accessibility & SEO
- [ ] Images have required alt text
- [ ] SEO metadata fields are included
- [ ] Content structure supports accessibility

### Anti-Patterns Avoided
- [ ] No "god objects" with 50+ fields
- [ ] Not over-normalized (too many tiny types)
- [ ] Not under-normalized (data duplication)
- [ ] No magic strings (using enums instead)
- [ ] Relationships are clear and well-documented
- [ ] Not modeled based on presentation (UI-driven)

## Implementation Plan

**Priority**: High / Medium / Low

**Dependencies:**

-
-
-

**Implementation Steps:**

1.
2.
3.

**Testing Plan:**

-
-
-

**Launch Checklist:**

- [ ] Schema validated
- [ ] Types generated
- [ ] Documentation complete
- [ ] Example content created
- [ ] Team trained
- [ ] Queries tested
- [ ] Performance validated

---

## Notes & Decisions

_Record any important decisions, trade-offs, or context here:_

_____________________________________________
_____________________________________________
_____________________________________________
