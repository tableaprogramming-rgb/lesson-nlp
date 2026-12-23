# Canvas LMS Module Instructions

This folder contains reusable templates for creating module instruction pages in Canvas LMS.

## Quick Start

### For Each Module:

1. **Copy the template** → Create a new folder: `module-00-math-foundations/`
2. **Paste the template** → Save as `INSTRUCTIONS.html` in that module folder
3. **Find & Replace** → Use these placeholders to customize for your module:

| Placeholder | Replace With |
|---|---|
| `[MODULE_NUMBER]` | e.g., `00`, `01`, `02` |
| `[MODULE_TITLE]` | e.g., `Mathematical Foundations`, `Intro to NLP` |
| `[BRIEF_SUBTITLE_OR_CONTEXT]` | One-line description of the module |
| `[DETAILED_OVERVIEW_2_3_SENTENCES]` | 2-3 sentence overview of what the module covers |
| `[OBJECTIVE_1]` through `[OBJECTIVE_4]` | Learning objectives students will achieve |
| `[CONCEPT_NAME]` | Name of each key concept |
| `[BRIEF_EXPLANATION_OF_CONCEPT_1]`, etc. | One sentence explanation of each concept |
| `[LINK_TO_SLIDES]` | URL to the module HTML presentation |
| `[LINK_TO_TRANSCRIPT]` | URL to the module markdown transcript |
| `[LINK_TO_CODE]` | URL to the module Python code examples |
| `[RESOURCE_1_TITLE]` | Title of additional learning resource |
| `[BRIEF_DESCRIPTION]` | What the resource covers |
| `[IMPORTANT_INFO_OR_PREREQUISITE]` | Any warnings or prerequisites |

## Template Structure

The template includes these sections:

- **📖 Overview** - What students will learn in this module
- **🎯 Learning Objectives** - 4 key objectives (customize as needed)
- **💡 Key Concepts** - 3 main concepts broken down simply (add/remove as needed)
- **📚 Resources & Materials** - Links to slides, transcripts, code, reading
- **⚠️ Important Note** - Any prerequisites or warnings (optional section)
- **🚀 Next Steps** - Action items for students
- **💪 Encouragement** - Final motivational message

## Style Notes

The template uses the same visual style as your assignment instructions:
- **Purple header** (#563d7c) for main title
- **Blue sections** (#0056b3) for key concepts and resources
- **Yellow warnings** (#ffc107) for important notes
- **Clean, readable typography** with consistent spacing
- **Icons** for visual interest and quick scanning

## Example Usage

### Module 00 - Math Foundations

```html
[MODULE_NUMBER] → 00
[MODULE_TITLE] → Mathematical Foundations
[BRIEF_SUBTITLE_OR_CONTEXT] → Matrices, Vectors & Discrete Math Essentials
[DETAILED_OVERVIEW_2_3_SENTENCES] → This module covers the mathematical foundations you'll need for NLP. You'll learn about matrices and vectors (building blocks for representing text), basic discrete math (combinatorics), and linear algebra operations (which power all machine learning).
```

## File Organization

Suggested folder structure:
```
canvas/
├── MODULE_INSTRUCTION_TEMPLATE.html    (← This template)
├── README.md                           (← This guide)
└── module-00-math-foundations/
    └── INSTRUCTIONS.html               (← Copy of template, customized)
└── module-01-intro-nlp/
    └── INSTRUCTIONS.html
└── module-02-topic-modeling/
    └── INSTRUCTIONS.html
```

## Tips

1. **Keep it short** - This is a quick intro, not the full assignment details
2. **Be specific** - Link directly to actual resources
3. **Use consistent formatting** - Don't modify the HTML structure, just the content
4. **Preview in Canvas** - Copy the HTML into Canvas and preview before publishing
5. **Test links** - Make sure all resource URLs are valid

## Questions?

If you need to:
- **Add more concepts** - Duplicate one of the concept boxes and customize
- **Remove a section** - Delete the entire div block for that section
- **Change colors** - Search & replace hex codes (e.g., #0056b3 for blue, #563d7c for purple)
- **Add more resources** - Duplicate a resource link item in the Resources section
