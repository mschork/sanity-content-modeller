import { defineType, defineField } from 'sanity'
import { DocumentIcon } from '@sanity/icons' // Replace with appropriate icon
// Alternative: import { FileText } from 'lucide-react'

/**
 * [CONTENT_TYPE_NAME] Schema
 *
 * [Brief description of what this content type represents]
 *
 * Usage: [When and where this content type is used]
 *
 * Best Practices Applied:
 * - Icon for better UX
 * - String literals for states (not booleans)
 * - Rich preview configuration
 * - Explicit validation rules
 * - Required alt text on images
 *
 * @example
 * // Example document:
 * {
 *   _type: '[contentTypeName]',
 *   title: 'Example Title',
 *   status: 'draft',
 *   // ... other fields
 * }
 */
export default defineType({
  name: '[contentTypeName]',
  title: '[Content Type Title]',
  type: 'document',
  icon: DocumentIcon, // Every document type should have an icon

  // Group fields into logical sections (Sanity v3+ uses 'groups' not 'fieldsets')
  groups: [
    {
      name: 'content',
      title: 'Content',
      icon: DocumentIcon, // Add icons to groups too
      default: true
    },
    {
      name: 'media',
      title: 'Media',
      icon: DocumentIcon // Replace with ImageIcon
    },
    {
      name: 'seo',
      title: 'SEO',
      icon: DocumentIcon // Replace with SearchIcon
    },
  ],

  fields: [
    // ========================================
    // Main Content Fields
    // ========================================

    defineField({
      name: 'title',
      title: 'Title',
      type: 'string',
      description: 'The main title of this content',
      validation: Rule => Rule.required()
        .max(200).warning('Shorter titles are better for SEO'),
      group: 'content'
    }),

    defineField({
      name: 'slug',
      title: 'Slug',
      type: 'slug',
      description: 'URL-friendly identifier',
      options: {
        source: 'title',
        maxLength: 96,
        slugify: input => input
          .toLowerCase()
          .replace(/\s+/g, '-')
          .replace(/[^\w-]+/g, '')
      },
      validation: Rule => Rule.required(),
      group: 'content'
    }),

    defineField({
      name: 'excerpt',
      title: 'Excerpt',
      type: 'text',
      description: 'Short summary (used in previews and SEO)',
      rows: 3,
      validation: Rule => Rule
        .max(160).warning('Excerpt should be under 160 characters for SEO'),
      group: 'content'
    }),

    // Rich Text Content
    defineField({
      name: 'content',
      title: 'Content',
      type: 'array',
      of: [
        {
          type: 'block',
          styles: [
            { title: 'Normal', value: 'normal' },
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
                    title: 'URL',
                    validation: Rule => Rule.uri({
                      scheme: ['http', 'https', 'mailto', 'tel']
                    })
                  }
                ]
              }
            ]
          }
        },
        {
          type: 'image',
          options: { hotspot: true },
          fields: [
            {
              name: 'alt',
              type: 'string',
              title: 'Alt text',
              description: 'Important for SEO and accessibility',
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
      group: 'content'
    }),

    // ========================================
    // Media Fields
    // ========================================

    defineField({
      name: 'featuredImage',
      title: 'Featured Image',
      type: 'image',
      description: 'Main image for this content',
      options: {
        hotspot: true,
        metadata: ['blurhash', 'lqip', 'palette']
      },
      fields: [
        {
          name: 'alt',
          type: 'string',
          title: 'Alt Text',
          description: 'Required for accessibility',
          validation: Rule => Rule.required()
        },
        {
          name: 'caption',
          type: 'string',
          title: 'Caption'
        }
      ],
      group: 'media'
    }),

    // ========================================
    // Relationship Fields
    // ========================================

    defineField({
      name: 'author',
      title: 'Author',
      type: 'reference',
      to: [{ type: 'person' }],
      description: 'The primary author of this content',
      validation: Rule => Rule.required()
    }),

    defineField({
      name: 'categories',
      title: 'Categories',
      type: 'array',
      of: [{ type: 'reference', to: [{ type: 'category' }] }],
      validation: Rule => Rule.max(3).warning('Consider limiting to 3 categories')
    }),

    // ========================================
    // Metadata Fields
    // ========================================

    defineField({
      name: 'publishedAt',
      title: 'Published At',
      type: 'datetime',
      description: 'When this content should be published',
      validation: Rule => Rule.custom((value, context) => {
        const status = (context.document as any)?.status
        if (status === 'published' && !value) {
          return 'Published content must have a publish date'
        }
        return true
      })
    }),

    defineField({
      name: 'status',
      title: 'Status',
      type: 'string',
      options: {
        list: [
          { title: 'Draft', value: 'draft' },
          { title: 'In Review', value: 'review' },
          { title: 'Published', value: 'published' },
          { title: 'Archived', value: 'archived' }
        ],
        layout: 'radio',
        direction: 'horizontal'
      },
      initialValue: 'draft'
    }),

    // ========================================
    // SEO Fields
    // ========================================

    defineField({
      name: 'seo',
      title: 'SEO',
      type: 'object',
      description: 'Search engine optimization settings',
      options: {
        collapsible: true,
        collapsed: true
      },
      fields: [
        {
          name: 'metaTitle',
          type: 'string',
          title: 'Meta Title',
          description: 'Override the default title for SEO',
          validation: Rule => Rule.max(60).warning('Meta titles should be under 60 characters')
        },
        {
          name: 'metaDescription',
          type: 'text',
          title: 'Meta Description',
          rows: 3,
          validation: Rule => Rule.max(160).warning('Meta descriptions should be under 160 characters')
        },
        {
          name: 'ogImage',
          type: 'image',
          title: 'Social Share Image',
          description: 'Image for social media sharing (Facebook, Twitter, etc.)'
        }
      ],
      group: 'seo'
    }),
  ],

  // ========================================
  // Initial Values
  // ========================================

  initialValue: {
    status: 'draft',
    publishedAt: new Date().toISOString()
  },

  // ========================================
  // Preview Configuration
  // ========================================

  preview: {
    select: {
      title: 'title',
      subtitle: 'author.name',
      media: 'featuredImage',
      status: 'status',
      publishedAt: 'publishedAt'
    },
    prepare({ title, subtitle, media, status, publishedAt }) {
      const date = publishedAt
        ? new Date(publishedAt).toLocaleDateString()
        : 'Not published'

      return {
        title: title || 'Untitled',
        subtitle: `${subtitle || 'No author'} • ${date}`,
        media,
        description: `Status: ${status || 'draft'}`
      }
    }
  },

  // ========================================
  // Ordering
  // ========================================

  orderings: [
    {
      title: 'Published Date, Newest',
      name: 'publishedDateDesc',
      by: [
        { field: 'publishedAt', direction: 'desc' }
      ]
    },
    {
      title: 'Published Date, Oldest',
      name: 'publishedDateAsc',
      by: [
        { field: 'publishedAt', direction: 'asc' }
      ]
    },
    {
      title: 'Title A-Z',
      name: 'titleAsc',
      by: [
        { field: 'title', direction: 'asc' }
      ]
    }
  ]
})
