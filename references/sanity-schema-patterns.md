# Sanity Schema Patterns and Best Practices

This reference provides Sanity-specific patterns, configurations, and best practices for implementing content models in Sanity CMS.

## Sanity Schema Basics

### Schema Structure

A Sanity schema file defines a document type:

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
      validation: Rule => Rule.required()
    }),
    // ... more fields
  ],
  preview: {
    select: {
      title: 'title',
      subtitle: 'author.name',
      media: 'mainImage'
    }
  }
})
```

### Field Types

**Primitive Types:**
- `string` - Short text (single line)
- `text` - Long text (multi-line)
- `number` - Numeric values
- `boolean` - True/false
- `date` - Date picker
- `datetime` - Date and time picker
- `url` - URL with validation
- `slug` - URL-friendly identifier

**Complex Types:**
- `array` - List of items
- `object` - Structured group of fields
- `reference` - Link to another document
- `image` - Image with metadata
- `file` - File upload
- `geopoint` - Geographic coordinates

**Rich Text:**
- `block` - Portable Text (rich text content)

## Reference Patterns

### Single Reference

**When to use:** One-to-one or many-to-one relationships

```typescript
defineField({
  name: 'author',
  title: 'Author',
  type: 'reference',
  to: [{ type: 'person' }],
  validation: Rule => Rule.required(),
  description: 'The primary author of this post'
})
```

**Query Pattern:**
```groq
*[_type == "blogPost"] {
  title,
  "authorName": author->name,
  "authorBio": author->biography
}
```

### Multiple References (Array)

**When to use:** Many-to-many relationships

```typescript
defineField({
  name: 'categories',
  title: 'Categories',
  type: 'array',
  of: [
    {
      type: 'reference',
      to: [{ type: 'category' }]
    }
  ],
  validation: Rule => Rule.max(5)
})
```

**Query Pattern:**
```groq
*[_type == "blogPost"] {
  title,
  "categories": categories[]->title
}
```

### Cross-Reference Pattern

**When to use:** Related content discovery

```typescript
// In blogPost schema
defineField({
  name: 'relatedPosts',
  title: 'Related Posts',
  type: 'array',
  of: [{ type: 'reference', to: [{ type: 'blogPost' }] }],
  validation: Rule => Rule.max(3)
})
```

### Weak References

**When to use:** Optional references that shouldn't prevent deletion

```typescript
defineField({
  name: 'relatedContent',
  title: 'Related Content',
  type: 'array',
  of: [
    {
      type: 'reference',
      to: [{ type: 'article' }, { type: 'video' }, { type: 'podcast' }],
      weak: true // Allows referenced document to be deleted
    }
  ]
})
```

### Reference with Custom Strength

**Trade-offs:**
- Strong (default): Prevents deletion of referenced document
- Weak: Allows deletion but may leave broken references

**Use weak references when:**
- Reference is optional/supplementary
- Referenced content may be archived
- You have cleanup processes for broken references

## Portable Text Patterns

### Basic Rich Text

```typescript
defineField({
  name: 'content',
  title: 'Content',
  type: 'array',
  of: [
    {
      type: 'block',
      styles: [
        { title: 'Normal', value: 'normal' },
        { title: 'H1', value: 'h1' },
        { title: 'H2', value: 'h2' },
        { title: 'H3', value: 'h3' },
        { title: 'Quote', value: 'blockquote' }
      ],
      lists: [
        { title: 'Bullet', value: 'bullet' },
        { title: 'Numbered', value: 'number' }
      ],
      marks: {
        decorators: [
          { title: 'Strong', value: 'strong' },
          { title: 'Emphasis', value: 'em' },
          { title: 'Code', value: 'code' }
        ],
        annotations: [
          {
            name: 'link',
            type: 'object',
            title: 'Link',
            fields: [
              {
                name: 'href',
                type: 'url',
                title: 'URL'
              }
            ]
          }
        ]
      }
    }
  ]
})
```

### Rich Text with Inline Images

```typescript
defineField({
  name: 'body',
  title: 'Body',
  type: 'array',
  of: [
    {
      type: 'block'
    },
    {
      type: 'image',
      options: { hotspot: true },
      fields: [
        {
          name: 'caption',
          type: 'string',
          title: 'Caption'
        },
        {
          name: 'alt',
          type: 'string',
          title: 'Alt text',
          description: 'Important for SEO and accessibility',
          validation: Rule => Rule.required()
        }
      ]
    }
  ]
})
```

### Rich Text with Custom Blocks

```typescript
// Define custom block types
const calloutBlock = {
  name: 'callout',
  type: 'object',
  title: 'Callout',
  fields: [
    {
      name: 'type',
      type: 'string',
      options: {
        list: [
          { title: 'Info', value: 'info' },
          { title: 'Warning', value: 'warning' },
          { title: 'Success', value: 'success' }
        ]
      }
    },
    {
      name: 'content',
      type: 'text',
      title: 'Content'
    }
  ],
  preview: {
    select: {
      type: 'type',
      content: 'content'
    },
    prepare({ type, content }) {
      return {
        title: `${type.toUpperCase()} Callout`,
        subtitle: content
      }
    }
  }
}

// Use in content field
defineField({
  name: 'content',
  type: 'array',
  of: [
    { type: 'block' },
    { type: 'image' },
    calloutBlock,
    { type: 'reference', to: [{ type: 'videoEmbed' }] }
  ]
})
```

### Custom Marks (Annotations)

```typescript
const internalLink = {
  name: 'internalLink',
  type: 'object',
  title: 'Internal Link',
  fields: [
    {
      name: 'reference',
      type: 'reference',
      to: [
        { type: 'blogPost' },
        { type: 'page' },
        { type: 'product' }
      ]
    }
  ]
}

// In block configuration
marks: {
  annotations: [
    {
      name: 'link',
      type: 'object',
      title: 'External Link',
      fields: [{ name: 'href', type: 'url' }]
    },
    internalLink
  ]
}
```

## Validation Patterns

### Required Fields

```typescript
defineField({
  name: 'title',
  type: 'string',
  validation: Rule => Rule.required()
    .error('Title is required')
})
```

### String Length Validation

```typescript
defineField({
  name: 'excerpt',
  type: 'text',
  validation: Rule => Rule.required()
    .min(50).warning('Excerpt should be at least 50 characters for SEO')
    .max(160).error('Excerpt must be under 160 characters')
})
```

### Number Range Validation

```typescript
defineField({
  name: 'rating',
  type: 'number',
  validation: Rule => Rule.required()
    .min(1)
    .max(5)
    .integer()
})
```

### Array Validation

```typescript
defineField({
  name: 'tags',
  type: 'array',
  of: [{ type: 'string' }],
  validation: Rule => Rule.required()
    .min(1).error('At least one tag is required')
    .max(10).warning('More than 10 tags may be excessive')
    .unique()
})
```

### Custom Validation

```typescript
defineField({
  name: 'publishDate',
  type: 'datetime',
  validation: Rule => Rule.custom((value, context) => {
    const status = context.document?.status

    if (status === 'published' && !value) {
      return 'Published posts must have a publish date'
    }

    if (value && new Date(value) > new Date()) {
      const daysInFuture = Math.ceil(
        (new Date(value).getTime() - Date.now()) / (1000 * 60 * 60 * 24)
      )
      if (daysInFuture > 30) {
        return 'Publish date should not be more than 30 days in the future'
      }
    }

    return true
  })
})
```

### Conditional Required

```typescript
defineField({
  name: 'externalUrl',
  type: 'url',
  validation: Rule => Rule.custom((value, context) => {
    const linkType = context.document?.linkType

    if (linkType === 'external' && !value) {
      return 'External URL is required when link type is external'
    }

    return true
  }),
  hidden: ({ document }) => document?.linkType !== 'external'
})
```

## Field Organization Patterns

### Fieldsets (Tabs)

```typescript
export default defineType({
  name: 'product',
  type: 'document',
  fieldsets: [
    {
      name: 'content',
      title: 'Content',
      options: { collapsible: false }
    },
    {
      name: 'media',
      title: 'Media',
      options: { collapsible: true, collapsed: false }
    },
    {
      name: 'seo',
      title: 'SEO',
      options: { collapsible: true, collapsed: true }
    },
    {
      name: 'settings',
      title: 'Settings',
      options: { collapsible: true, collapsed: true }
    }
  ],
  fields: [
    defineField({
      name: 'title',
      type: 'string',
      fieldset: 'content'
    }),
    defineField({
      name: 'description',
      type: 'text',
      fieldset: 'content'
    }),
    defineField({
      name: 'images',
      type: 'array',
      of: [{ type: 'image' }],
      fieldset: 'media'
    }),
    defineField({
      name: 'metaTitle',
      type: 'string',
      fieldset: 'seo'
    })
  ]
})
```

### Conditional Fields

```typescript
defineField({
  name: 'customUrl',
  type: 'url',
  title: 'Custom URL',
  hidden: ({ document }) => document?.useAutoSlug !== false,
  description: 'Only shown when auto-slug is disabled'
})
```

### Read-Only Fields

```typescript
defineField({
  name: 'slug',
  type: 'slug',
  options: {
    source: 'title',
    maxLength: 96
  },
  readOnly: ({ document }) => !!document?.publishedAt,
  description: 'Cannot be changed after publication'
})
```

## Asset Management Patterns

### Image with Metadata

```typescript
defineField({
  name: 'featuredImage',
  title: 'Featured Image',
  type: 'image',
  options: {
    hotspot: true, // Enable cropping
    metadata: ['blurhash', 'lqip', 'palette'] // Automatic metadata extraction
  },
  fields: [
    {
      name: 'alt',
      type: 'string',
      title: 'Alt Text',
      validation: Rule => Rule.required()
        .error('Alt text is required for accessibility')
    },
    {
      name: 'caption',
      type: 'string',
      title: 'Caption'
    },
    {
      name: 'attribution',
      type: 'string',
      title: 'Photo Credit'
    }
  ]
})
```

### Image Gallery

```typescript
defineField({
  name: 'gallery',
  title: 'Image Gallery',
  type: 'array',
  of: [
    {
      type: 'image',
      options: { hotspot: true },
      fields: [
        {
          name: 'alt',
          type: 'string',
          title: 'Alt text',
          validation: Rule => Rule.required()
        },
        {
          name: 'caption',
          type: 'string',
          title: 'Caption'
        }
      ]
    }
  ],
  validation: Rule => Rule.max(20)
})
```

### File Uploads

```typescript
defineField({
  name: 'downloadableResource',
  title: 'Downloadable Resource',
  type: 'file',
  options: {
    accept: '.pdf,.doc,.docx,.xls,.xlsx' // Restrict file types
  },
  fields: [
    {
      name: 'title',
      type: 'string',
      title: 'File Title'
    },
    {
      name: 'description',
      type: 'text',
      title: 'Description'
    }
  ]
})
```

### Video Embed Pattern

```typescript
export const videoEmbed = defineType({
  name: 'videoEmbed',
  title: 'Video Embed',
  type: 'object',
  fields: [
    {
      name: 'title',
      type: 'string',
      title: 'Title'
    },
    {
      name: 'url',
      type: 'url',
      title: 'Video URL',
      description: 'YouTube, Vimeo, or other embeddable video URL',
      validation: Rule => Rule.required()
    },
    {
      name: 'thumbnail',
      type: 'image',
      title: 'Custom Thumbnail',
      description: 'Optional custom thumbnail (will use video platform default if not provided)'
    }
  ],
  preview: {
    select: {
      title: 'title',
      url: 'url',
      media: 'thumbnail'
    },
    prepare({ title, url }) {
      return {
        title: title || 'Video Embed',
        subtitle: url
      }
    }
  }
})
```

## Slug Patterns

### Auto-Generate Slug from Title

```typescript
defineField({
  name: 'slug',
  title: 'Slug',
  type: 'slug',
  options: {
    source: 'title',
    maxLength: 96,
    slugify: input => input
      .toLowerCase()
      .replace(/\s+/g, '-')
      .replace(/[^\w-]+/g, '')
  },
  validation: Rule => Rule.required()
})
```

### Unique Slug Validation

```typescript
defineField({
  name: 'slug',
  type: 'slug',
  options: {
    source: 'title'
  },
  validation: Rule => Rule.required().custom(async (slug, context) => {
    if (!slug || !slug.current) return true

    const { document, getClient } = context
    const client = getClient({ apiVersion: '2023-01-01' })
    const id = document._id.replace(/^drafts\./, '')
    const params = {
      draft: `drafts.${id}`,
      published: id,
      slug: slug.current
    }

    const query = `!defined(*[
      _type == $type &&
      !(_id in [$draft, $published]) &&
      slug.current == $slug
    ][0]._id)`

    const result = await client.fetch(query, { ...params, type: document._type })

    return result || 'Slug is already in use'
  })
})
```

## Preview Configuration

### Basic Preview

```typescript
preview: {
  select: {
    title: 'title',
    subtitle: 'author.name',
    media: 'mainImage'
  }
}
```

### Custom Preview with Prepare

```typescript
preview: {
  select: {
    title: 'title',
    author: 'author.name',
    publishDate: 'publishDate',
    status: 'status',
    media: 'featuredImage'
  },
  prepare({ title, author, publishDate, status, media }) {
    const date = publishDate
      ? new Date(publishDate).toLocaleDateString()
      : 'Not published'

    return {
      title: title || 'Untitled',
      subtitle: `${author || 'No author'} • ${date}`,
      media,
      description: `Status: ${status || 'draft'}`
    }
  }
}
```

## Initial Values

### Set Default Values

```typescript
export default defineType({
  name: 'blogPost',
  type: 'document',
  initialValue: {
    status: 'draft',
    publishDate: new Date().toISOString(),
    featured: false,
    allowComments: true
  },
  fields: [/* ... */]
})
```

### Dynamic Initial Values

```typescript
initialValue: () => ({
  publishDate: new Date().toISOString(),
  author: {
    _type: 'reference',
    _ref: 'current-user-id' // Would need to be dynamically determined
  }
})
```

## Schema Organization Best Practices

### Directory Structure

```
schemas/
├── index.ts              # Schema registry
├── documents/            # Document types
│   ├── blogPost.ts
│   ├── page.ts
│   └── product.ts
├── objects/              # Reusable objects
│   ├── seo.ts
│   ├── callout.ts
│   └── videoEmbed.ts
└── fields/               # Shared field definitions
    ├── portableText.ts
    └── slug.ts
```

### Shared Object Types

**SEO Object (reusable across schemas):**
```typescript
// schemas/objects/seo.ts
export default {
  name: 'seo',
  title: 'SEO',
  type: 'object',
  options: {
    collapsible: true,
    collapsed: true
  },
  fields: [
    {
      name: 'metaTitle',
      title: 'Meta Title',
      type: 'string',
      validation: Rule => Rule.max(60)
    },
    {
      name: 'metaDescription',
      title: 'Meta Description',
      type: 'text',
      validation: Rule => Rule.max(160)
    },
    {
      name: 'ogImage',
      title: 'Open Graph Image',
      type: 'image'
    }
  ]
}

// Use in multiple document types
defineField({
  name: 'seo',
  title: 'SEO',
  type: 'seo'
})
```

## Advanced Patterns

### Modular Page Builder

```typescript
export default defineType({
  name: 'page',
  type: 'document',
  fields: [
    defineField({
      name: 'title',
      type: 'string',
      validation: Rule => Rule.required()
    }),
    defineField({
      name: 'sections',
      title: 'Page Sections',
      type: 'array',
      of: [
        { type: 'hero' },
        { type: 'textBlock' },
        { type: 'imageGallery' },
        { type: 'testimonials' },
        { type: 'cta' },
        { type: 'faq' }
      ]
    })
  ]
})
```

### Polymorphic References

```typescript
defineField({
  name: 'relatedContent',
  title: 'Related Content',
  type: 'array',
  of: [
    {
      type: 'reference',
      to: [
        { type: 'article' },
        { type: 'video' },
        { type: 'podcast' },
        { type: 'product' }
      ]
    }
  ]
})
```

### Conditional Reference Filters

```typescript
defineField({
  name: 'category',
  type: 'reference',
  to: [{ type: 'category' }],
  options: {
    filter: 'type == $type',
    filterParams: { type: 'blog' }
  }
})
```

## Performance Considerations

### Reference Projection

When querying, project only needed fields from references:

```groq
*[_type == "blogPost"] {
  title,
  "authorName": author->name,  // Only get name, not entire author document
  "categoryTitles": categories[]->title
}
```

### Avoid Over-Fetching

Don't dereference everything:

```groq
// ❌ Bad: Fetches all referenced documents completely
*[_type == "blogPost"] {
  ...,
  author->,
  categories[]->,
  relatedPosts[]->
}

// ✅ Good: Only fetch what you need
*[_type == "blogPost"] {
  title,
  slug,
  "authorName": author->name,
  "categoryTitles": categories[]->title
}
```

## Summary Checklist

When creating Sanity schemas:

- [ ] Use appropriate field types for data
- [ ] Add validation rules for data quality
- [ ] Provide helpful descriptions and titles
- [ ] Configure meaningful previews
- [ ] Use fieldsets to organize complex schemas
- [ ] Add alt text to all images
- [ ] Use references appropriately (vs embedding)
- [ ] Configure Portable Text for content needs
- [ ] Set up proper slug generation
- [ ] Consider initial values for better UX
- [ ] Document custom patterns and blocks
- [ ] Test queries for performance

## Sanity Studio Opinionated Best Practices

These patterns come from Sanity's official opinionated guide and represent strongly-held conventions that have proven effective in production.

### TypeScript-First Approach

**Always initialize projects with TypeScript enabled.**

Benefits:
- Better debugging capabilities
- Type safety throughout schema definitions
- Enhanced IDE support

**Use schema helpers consistently:**
```typescript
import { defineType, defineField, defineArrayMember } from 'sanity'

export default defineType({
  name: 'blogPost',
  type: 'document',
  fields: [
    defineField({
      name: 'tags',
      type: 'array',
      of: [
        defineArrayMember({
          type: 'string'
        })
      ]
    })
  ]
})
```

Why: `defineType`, `defineField`, and `defineArrayMember` provide cleaner authoring and better error messages.

### Avoid Boolean Fields

**Prefer string literal fields over booleans** for document states.

❌ **Bad: Boolean Field**
```typescript
{
  name: 'published',
  type: 'boolean'
}
```

Problems:
- Two states are often not enough
- Difficult to add intermediate states later
- Requires migration when expanding options
- Ambiguous defaults

✅ **Good: String Literals**
```typescript
{
  name: 'status',
  type: 'string',
  options: {
    list: [
      { title: 'Draft', value: 'draft' },
      { title: 'In Review', value: 'review' },
      { title: 'Published', value: 'published' },
      { title: 'Archived', value: 'archived' }
    ]
  },
  initialValue: 'draft'
}
```

Benefits:
- Easy to add more states
- Self-documenting
- Use `coalesce()` in GROQ for flexible defaults
- No migration needed to expand options

### Reference Field Strategy

**Start with arrays of references, even if limiting to one item.**

❌ **Avoid: Single Reference (when may expand)**
```typescript
{
  name: 'author',
  type: 'reference',
  to: [{ type: 'person' }]
}
```

✅ **Better: Array of References**
```typescript
{
  name: 'authors', // Note: plural
  type: 'array',
  of: [{ type: 'reference', to: [{ type: 'person' }] }],
  validation: Rule => Rule.max(1) // Limit to one for now
}
```

Why:
- Prevents future refactoring
- Easier to expand to multiple authors later
- Query syntax remains consistent
- Just remove/update validation to allow more

**When you know it will always be singular:**
Use single reference if truly one-to-one (e.g., `featuredImage`)

**Field Naming:**
Use plural names for reference arrays: `authors`, `categories`, `tags`

### Icons for Every Type

**Add icons to all document and object types.**

```typescript
import { DocumentIcon } from '@sanity/icons'
// or
import { FileText } from 'lucide-react'

export default defineType({
  name: 'blogPost',
  icon: DocumentIcon, // or FileText
  // ... rest of schema
})
```

Also add icons to field groups:

```typescript
fieldsets: [
  {
    name: 'seo',
    title: 'SEO',
    icon: SearchIcon,
    options: { collapsible: true }
  }
]
```

Benefits:
- Better visual scanning
- Improved UX
- Professional appearance

### Rich Preview Configuration

**Every document should have a customized preview.**

❌ **Minimal Preview**
```typescript
preview: {
  select: {
    title: 'title'
  }
}
```

✅ **Rich Preview**
```typescript
preview: {
  select: {
    title: 'title',
    subtitle: 'author.name',
    media: 'featuredImage',
    status: 'status',
    publishDate: 'publishedAt'
  },
  prepare({ title, subtitle, media, status, publishDate }) {
    const date = publishDate
      ? new Date(publishDate).toLocaleDateString()
      : 'Not published'

    return {
      title: title || 'Untitled',
      subtitle: `${subtitle || 'No author'} • ${date}`,
      media,
      description: `Status: ${status || 'draft'}`
    }
  }
}
```

Benefits:
- Editors can see critical info at a glance
- Reduces need to open documents
- Shows computed values
- Improves content discovery

### Field Groups for Complex Schemas

**Use field groups when schemas exceed a few fields.**

```typescript
groups: [
  {
    name: 'content',
    title: 'Content',
    icon: DocumentTextIcon
  },
  {
    name: 'media',
    title: 'Media',
    icon: ImageIcon
  },
  {
    name: 'seo',
    title: 'SEO',
    icon: SearchIcon,
    default: false // Not default tab
  },
  {
    name: 'settings',
    title: 'Settings',
    icon: CogIcon
  }
]

fields: [
  defineField({
    name: 'title',
    type: 'string',
    group: 'content'
  }),
  defineField({
    name: 'featuredImage',
    type: 'image',
    group: 'media'
  })
  // ... more fields
]
```

Benefits:
- Organizes complex schemas
- Reduces cognitive load
- Groups related fields
- Better for editors

**Note:** Use `groups` (not `fieldsets`) in Sanity v3+

## GROQ Query Best Practices

### Query Naming Convention

**Use SCREAMING_SNAKE_CASE for query constants.**

```typescript
const POSTS_QUERY = defineQuery(`
  *[_type == "blogPost"] {
    title,
    slug,
    "author": author->name
  }
`)
```

Why:
- Distinguishes queries from other constants
- Conventional in the ecosystem
- `defineQuery` enables syntax highlighting
- Provides TypeGen support

### Explicit Projections

**Never use spread operators in production queries.**

❌ **Bad: Using Spread**
```groq
*[_type == "blogPost"] {
  ...,
  author->,
  categories[]->
}
```

Problems:
- Over-fetches data
- Performance impact
- Unpredictable payload size
- Harder to reason about

✅ **Good: Explicit Projection**
```groq
*[_type == "blogPost"] {
  _id,
  _createdAt,
  title,
  slug,
  excerpt,
  "author": author->{
    name,
    image
  },
  "categories": categories[]->title
}
```

Benefits:
- Explicit about data needs
- Better performance
- Predictable payload
- Self-documenting

### Null Handling in Queries

**Use `defined()` to filter and `coalesce()` for defaults.**

**Filter out incomplete documents:**
```groq
*[
  _type == "blogPost" &&
  defined(slug) &&
  defined(title)
]
```

**Provide fallback values:**
```groq
*[_type == "blogPost"] {
  title,
  status: coalesce(status, "draft"),
  publishedAt: coalesce(publishedAt, _createdAt),
  "authorName": coalesce(author->name, "Anonymous")
}
```

Benefits:
- Reduces defensive null-checking in apps
- Provides sensible defaults
- Cleaner consuming code
- Fewer runtime errors

### Variables Over String Interpolation

**Use `$variables` instead of string interpolation.**

❌ **Bad: String Interpolation**
```typescript
const slug = 'my-post'
const query = `*[_type == "blogPost" && slug.current == "${slug}"]`
```

Problems:
- Potential injection issues
- Harder to read
- No type safety
- Error-prone

✅ **Good: Query Parameters**
```typescript
const query = `*[_type == "blogPost" && slug.current == $slug]`
const params = { slug: 'my-post' }

await client.fetch(query, params)
```

Benefits:
- Type-safe
- Secure
- Clearer intent
- Better performance (query caching)

**Exception:** When unavoidable (e.g., dynamic attribute access):
```groq
// This is okay when attribute name must be dynamic
*[_type == "blogPost"] {
  "${language}Title": title
}
```

## Project Structure Best Practices

### Recommended Directory Structure

```
src/
├── schemaTypes/          # All schema definitions
│   ├── documents/        # Document types
│   ├── objects/          # Object types
│   └── index.ts          # Schema registry
├── structure/            # Desk structure customization
├── plugins/              # Custom plugins
├── presentation/         # Presentation views
├── badges/              # Custom badges
└── actions/             # Custom actions
```

### Schema File Organization

**Colocate related files:**
```
schemaTypes/
├── blogPost/
│   ├── index.ts          # Schema definition
│   ├── blogPostInput.tsx # Custom input
│   └── blogPostPreview.tsx # Custom preview
└── person/
    └── index.ts
```

**Export pattern:**
```typescript
// blogPost/index.ts
export default defineType({
  name: 'blogPost',
  // ... schema
})

// schemaTypes/index.ts
import blogPost from './blogPost'
import person from './person'

export const schemaTypes = [blogPost, person]
```

### Studio as Separate Application

**Keep Studio as a separate app, not an embedded route.**

❌ **Avoid:**
```
app/
└── studio/
    └── [[...index]]/
        └── page.tsx  # Studio embedded in Next.js
```

✅ **Better:**
```
apps/
├── web/              # Next.js app
└── studio/           # Sanity Studio
    └── sanity.config.ts
```

Why:
- Better separation of concerns
- Independent deployment
- Easier to scale
- Simpler upgrades

## Code Quality Standards

### ESLint Configuration

**Recommended ESLint setup:**

```javascript
// .eslintrc
{
  "extends": [
    "sanity",
    "plugin:react/recommended",
    "plugin:react-hooks/recommended",
    "prettier"
  ],
  "plugins": [
    "simple-import-sort",
    "import"
  ],
  "rules": {
    "simple-import-sort/imports": "error",
    "simple-import-sort/exports": "error",
    "import/no-default-export": "error", // Except in required places
    "@typescript-eslint/explicit-module-boundary-types": "error"
  },
  "overrides": [
    {
      "files": ["*.config.ts", "**/schemaTypes/**"],
      "rules": {
        "import/no-default-export": "off"
      }
    }
  ]
}
```

**Key rules:**
- Ban default exports (except where required by framework)
- Enforce type imports
- Auto-sort imports
- Prettier for formatting

**Format entire codebase:**
```bash
eslint . --fix
```

### Plugin Architecture

**Combine related features into custom plugins.**

```typescript
// plugins/myFeature/index.ts
import { definePlugin } from 'sanity'

export const myFeaturePlugin = definePlugin({
  name: 'my-feature',
  schema: {
    types: [/* schema types */]
  },
  document: {
    actions: [/* custom actions */],
    badges: [/* custom badges */]
  },
  form: {
    components: {
      /* custom inputs */
    }
  }
})

// sanity.config.ts
import { myFeaturePlugin } from './plugins/myFeature'

export default defineConfig({
  plugins: [
    myFeaturePlugin()
    // Toggle entire feature by adding/removing
  ]
})
```

Benefits:
- Modular feature organization
- Easy to enable/disable features
- Reusable across projects
- Can be published to npm

## Philosophy

These patterns represent **"strongly held opinions, loosely held"** from the Sanity team.

**Key Principle:**
Adapt based on your project's realities, but use these as defaults to eliminate decision paralysis and focus on solving real problems.

**When to deviate:**
- Project-specific constraints
- Team preferences
- Performance requirements
- Legacy compatibility

**When to follow strictly:**
- Starting new projects
- No strong reason to do otherwise
- Team lacks consensus
- Want consistency with ecosystem

## Additional Resources

- [Sanity Schema Documentation](https://www.sanity.io/docs/schema-types)
- [GROQ Query Cheat Sheet](https://www.sanity.io/docs/query-cheat-sheet)
- [Portable Text Specification](https://www.portabletext.org/)
- [An Opinionated Guide to Sanity Studio](https://www.sanity.io/docs/developer-guides/an-opinionated-guide-to-sanity-studio)
