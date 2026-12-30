# Usability, Accessibility, and Validation

## Usability review
Review against practical heuristics:
- Visibility of system status and timely feedback
- Match between interface language and user mental models
- User control, undo, and safe exits
- Consistency and established conventions
- Error prevention and useful recovery
- Recognition over recall
- Efficient paths without hiding essential choices
- Clear, focused information and help

For each issue report location, evidence, affected task, impact, severity, and a concrete recommendation. Distinguish observed defects from reviewer hypotheses.

## Accessibility checks
Use WCAG 2.2 as a reference framework where appropriate. Consider:
- Text and non-text contrast
- Semantic headings, landmarks, labels, and accessible names
- Keyboard access, visible focus, logical focus order, and no keyboard traps
- Screen-reader announcements for dynamic status and errors
- Text resizing, reflow, zoom, and readable line lengths
- Meaningful alt text and decorative image handling
- Captions and transcripts for media
- Touch target size and spacing
- Reduced motion and avoiding color-only communication
- Clear form instructions, error identification, and recovery

Automated checks cannot establish full accessibility. Include manual keyboard and assistive-technology testing and consult applicable standards and specialists for consequential products. Never claim compliance from a checklist alone.

## Usability test plan
Define the learning objective, participant criteria, realistic scenarios, task prompts, environment, consent, success criteria, and note-taking approach. Avoid coaching participants toward the intended path. Measure task completion, errors, time where meaningful, assistance, and participant feedback; explain sample limitations.

## Experiment design
State the hypothesis, target audience, variants, primary metric, guardrails, duration rationale, and decision rule before launch. Check instrumentation, sample allocation, novelty effects, and confounding factors. Do not claim causation from observational changes alone.

## Prioritization
A useful issue record includes:
- Severity: blocker, high, medium, low
- User impact and affected tasks
- Evidence strength and frequency
- Reach or exposure when known
- Implementation effort and dependencies
- Recommended next action

Avoid false precision in scores. Fix barriers to core tasks and accessibility before cosmetic refinements.

## Final review
Verify that recommendations preserve user control, privacy, transparent pricing and consent, understandable errors, and safe recovery. Do not use deceptive urgency, hidden costs, obstructive cancellation, or manipulative consent patterns.
