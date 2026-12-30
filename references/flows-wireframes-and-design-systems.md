# Flows, Wireframes, and Design Systems

## Task flows
Represent each flow as:
1. Entry point and user intent
2. Required information and prerequisites
3. User action
4. System response and feedback
5. Decision or branching condition
6. Success state
7. Error, empty, loading, and recovery states
8. Exit or next step

Check for dead ends, unclear labels, unnecessary steps, lost progress, destructive actions without confirmation, and inaccessible alternatives.

## Information architecture
Organize content around user tasks and mental models. Define navigation labels, hierarchy, search, filters, and cross-links. Test whether users can predict where an item belongs; avoid internal team terminology when users do not understand it.

## Text wireframe format
For each screen specify:
- Screen name and purpose
- Primary user and task
- Main regions and content hierarchy
- Primary and secondary actions
- Components and variants
- Default, focus, hover, pressed, disabled, loading, empty, error, and success states as applicable
- Responsive changes and content priorities
- Accessibility and keyboard behavior
- Open questions and assumptions

A text wireframe is a specification, not a visual mockup. Use concise layout descriptions or ASCII only when useful.

## Design system foundations
Define semantic tokens rather than hard-coding values throughout the interface:
- Color roles: text, surface, border, action, feedback, focus
- Typography: family, scale, weight, line height, readable measure
- Spacing and sizing scale
- Layout breakpoints and container rules
- Radius, elevation, and motion conventions
- Icon style and illustration rules

Document component anatomy, variants, when to use, when not to use, content rules, interaction states, and accessibility behavior. Keep components flexible without creating needless variants.

## Responsive behavior
Prioritize content and task continuity, not simply shrinking desktop layouts. Specify what stacks, reflows, collapses, scrolls, or becomes sticky. Preserve accessible reading and focus order. Avoid relying on hover for essential functionality.

## Handoff quality
Include realistic content, validation rules, error messages, loading behavior, empty states, permission states, and edge cases. Provide acceptance criteria that can be observed and tested. Mark unresolved decisions instead of silently inventing product behavior.
