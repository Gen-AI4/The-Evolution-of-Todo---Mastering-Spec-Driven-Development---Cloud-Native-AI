---
name: phase1-spec-driven-dev
description: Comprehensive guide for Phase I spec-driven development learning. Use this skill when students, developers, or instructors are working on Phase I software development projects that emphasize specification-driven methodology with Claude Code. Triggers include writing/reviewing Constitution documents, creating/refining feature specifications, debugging spec-implementation mismatches, learning spec-driven development workflow, or any query about Phase I learning objectives, technical skills (Python fundamentals, in-memory state management, console applications, input validation), Spec-Kit Plus methodology, or translating requirements into executable specifications.
---

# Phase I: Spec-Driven Development Skill

## Overview

This skill supports Phase I software development projects that use the **spec-driven development** methodology. It helps students, developers, and instructors master the practice of writing precise specifications that AI tools (Claude Code) can execute deterministically.

**Core Philosophy**: Specifications are the source of truth. Code is generated from specs, not written manually. When bugs occur, refine the spec and regenerate—don't edit code directly.

## When to Use This Skill

Use this skill for:

1. **Writing Project Constitutions**: Creating foundational principles that govern a Phase I project
2. **Creating Feature Specifications**: Writing detailed, unambiguous specs for features
3. **Reviewing Specifications**: Evaluating spec quality before implementation
4. **Debugging via Spec Refinement**: Fixing issues by updating specs, not code
5. **Learning Phase I Skills**: Understanding technical and methodological concepts
6. **Using Claude Code**: Generating deterministic code from specifications
7. **Applying Spec-Kit Plus**: Following the SpecifyPlus workflow and commands

## Phase I Constraints

All Phase I projects must adhere to these technical constraints:

- **In-memory state management only** (no external databases)
- **Console-based interface** (no GUI)
- **Python 3.x** as primary language
- **No manual coding** (all code generated from specifications via Claude Code)
- **Spec-driven workflow** (specifications created before implementation)

## Quick Start Guide

### For Students: Writing Your First Spec

1. **Read the learning objectives**: See `references/phase1-learning-objectives.md`
2. **Create your Constitution**: Use template in `assets/constitution-template.md`
3. **Write a feature spec**: Use template in `assets/spec-template.md`
4. **Review your spec**: Use checklist in `assets/checklist-review.md`
5. **Implement via Claude Code**: Use `/sp.spec` and `/sp.implement` commands
6. **Test against spec**: Verify implementation matches requirements
7. **Refine and iterate**: Update spec if issues found, regenerate code

### For Instructors: Supporting Students

1. **Share templates**: Provide Constitution and Spec templates from `assets/`
2. **Teach methodology**: Reference `references/phase1-learning-objectives.md`
3. **Review student specs**: Use `assets/checklist-review.md` as rubric
4. **Guide debugging**: Reinforce "refine spec, not code" principle
5. **Assess learning**: Check against Phase I Success Checklist in learning objectives

### For Developers: Learning Spec-Driven Approach

1. **Understand the workflow**: Read `references/specifyplus-methodology.md`
2. **Practice specification writing**: Start with simple features, use templates
3. **Master Claude Code**: Learn to write specs that generate deterministic code
4. **Develop discipline**: Resist temptation to manually edit generated code
5. **Think systematically**: Design for extensibility and future phases

## Core Concepts

### 1. The Constitution

**Purpose**: Define unchanging principles that govern your entire project.

**Key Components**:
- Core principles (code quality, testing standards, UX, performance)
- Technical constraints (Phase I limitations)
- Development workflow (how you'll build features)
- Success criteria (what "done" looks like)

**Template**: Use `assets/constitution-template.md` as starting point.

**Best Practice**: Reference Constitution in every feature spec to ensure alignment.

### 2. Feature Specifications

**Purpose**: Define EXACTLY what a feature should do, in sufficient detail for Claude Code to implement correctly.

**Critical Elements**:
- **Functional Requirements**: Step-by-step behavior with inputs, processes, outputs
- **Technical Specifications**: Data structures, functions, algorithms with types
- **Input Validation**: All validation rules with exact error messages
- **Console Interface Design**: Exact prompts, menus, and output formats
- **Test Cases**: Given/When/Then scenarios for all requirements
- **Edge Cases**: Uncommon scenarios and error conditions

**Template**: Use `assets/spec-template.md` as starting point.

**Golden Rule**: If it's not in the spec, it won't be in the code. Be exhaustively clear.

### 3. Iterative Refinement

**The Cycle**:
```
Write Spec → Review → Implement → Test → Find Issues → Refine Spec → Regenerate
     ↑                                                                    ↓
     └────────────────────────────────────────────────────────────────────┘
```

**Key Insight**: Bugs indicate spec ambiguities or gaps. Fix the spec, not the code.

**Refinement Triggers**:
- Implementation doesn't match expectations → Spec was ambiguous
- Edge case not handled → Spec didn't specify behavior
- Error message unclear → Spec didn't define exact text
- Unexpected behavior → Spec didn't cover that scenario

### 4. No Manual Coding Discipline

**The Rule**: Never edit generated code directly. Always update specs first, then regenerate.

**Why This Matters**:
- Specs remain reliable documentation
- Code is always traceable to specifications
- Builds transferable skill for working with AI tools
- Prevents drift between spec and implementation

**Exception**: Fixing obvious typos that don't change logic (but still update spec afterward).

## Working with Claude Code

### Preparing Specifications for Claude Code

Claude Code generates best code when specs are:

1. **Explicit**: "Display menu with options 1-3 and 0 to exit" not "show a menu"
2. **Complete**: Cover all branches, edge cases, error conditions
3. **Precise**: Exact prompts, error messages, output formats
4. **Typed**: Specify data types for all structures and parameters
5. **Tested**: Include comprehensive test cases

### Common Prompt Patterns

**Creating Constitution**:
```
/sp.constitution Create principles focused on:
- Code generated from specifications (no manual coding)
- In-memory state management only
- Console-based user interface
- Comprehensive input validation
- Modular, maintainable design
```

**Creating Specification**:
```
/sp.spec Create a specification for [feature name] that:
- Follows the project Constitution
- Uses the spec template structure
- Includes all validation rules and exact error messages
- Provides console interface mockups
- Contains comprehensive test cases
```

**Implementation**:
```
/sp.implement
```

### Reviewing Generated Code

Always review generated code to verify:

- [ ] Matches all requirements in spec
- [ ] Handles all edge cases specified
- [ ] Uses exact text for prompts and errors
- [ ] Follows Phase I constraints
- [ ] Implements specified data structures and types
- [ ] Includes validation as specified

**If code doesn't match spec**: Don't edit code—refine spec and regenerate.

## Specification Quality Standards

### Minimum Quality Criteria

Use `assets/checklist-review.md` to verify specs meet these standards:

1. **Completeness**: All requirements, edge cases, and test cases documented
2. **Clarity**: No ambiguous language, all terms used consistently
3. **Precision**: Exact values, text, and formats specified
4. **Determinism**: Same inputs always produce same outputs (as specified)
5. **Phase I Compliance**: Adheres to all Phase I constraints
6. **Modularity**: Promotes separation of concerns
7. **Testability**: Every requirement can be verified
8. **Traceability**: Maps to Constitution and original requirements

### Red Flags in Specifications

Avoid vague language like:
- ❌ "Handle errors appropriately"
- ❌ "Display a nice message"
- ❌ "Validate the input"
- ❌ "Create a good user experience"

Use precise language instead:
- ✅ "If input is empty, display: 'Error: Name cannot be empty. Please try again.'"
- ✅ "Validate email format using regex pattern: ^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$"
- ✅ "Display menu: '1. Add Task\\n2. View Tasks\\n3. Complete Task\\n0. Exit\\n\\nEnter choice: '"

## Common Workflows

### Workflow 1: Starting a New Project

1. Review Phase I learning objectives: `references/phase1-learning-objectives.md`
2. Create project Constitution using template: `assets/constitution-template.md`
3. Identify core features and user stories
4. Prioritize features for implementation order
5. Write spec for first feature using template: `assets/spec-template.md`
6. Review spec with checklist: `assets/checklist-review.md`
7. Implement via Claude Code
8. Test and iterate

### Workflow 2: Writing a Feature Specification

1. Start with spec template: `assets/spec-template.md`
2. Fill in all sections systematically:
   - Overview and user story
   - Functional requirements with inputs/processes/outputs
   - Technical specifications with data structures and functions
   - Input validation rules and error messages
   - Console interface design with exact text
   - Test cases for all scenarios
   - Acceptance criteria checklist
3. Review against Constitution principles
4. Check with quality checklist: `assets/checklist-review.md`
5. Refine any ambiguous or incomplete sections
6. Get peer/mentor review if available
7. Mark as "Approved" and implement

### Workflow 3: Debugging via Spec Refinement

When implementation has bugs or doesn't match expectations:

1. **Identify the issue**: What behavior is wrong?
2. **Check the spec**: What did the spec say should happen?
3. **Diagnose root cause**:
   - Was spec ambiguous? → Add clarity
   - Was edge case not specified? → Add edge case to spec
   - Was error handling missing? → Add error handling requirements
   - Was validation incomplete? → Add validation rules
4. **Update spec**: Fix the gap/ambiguity in specification
5. **Document change**: Add to revision history with rationale
6. **Regenerate code**: Use Claude Code to implement updated spec
7. **Test again**: Verify issue is resolved
8. **Iterate if needed**: Repeat until behavior matches intent

**Never edit generated code directly** - always update spec first.

### Workflow 4: Reviewing Student Specifications

As an instructor or peer reviewer:

1. Use checklist: `assets/checklist-review.md`
2. Check each section systematically
3. Mark items that fail with specific feedback
4. Look for common issues:
   - Vague language ("handle appropriately")
   - Missing edge cases
   - Incomplete validation rules
   - Ambiguous requirements
   - Untestable acceptance criteria
5. Provide constructive feedback with examples
6. Guide student to refine spec before implementation
7. Re-review after refinements

## Troubleshooting

### "Claude Code generated code that doesn't match my spec"

**Diagnosis**: Spec was likely ambiguous or incomplete.

**Solution**:
1. Compare implementation to spec requirement by requirement
2. Identify which requirements were misinterpreted
3. Add clarity/detail to those requirements in spec
4. Provide examples in spec if helpful
5. Regenerate code with refined spec

### "I found a bug and want to fix it in the code"

**Diagnosis**: This violates the "no manual coding" discipline.

**Solution**:
1. Identify what the spec should have said to prevent this bug
2. Update the spec with correct/complete requirement
3. Regenerate code from updated spec
4. Test to verify bug is fixed
5. Document the spec change in revision history

**Why**: This ensures spec remains source of truth and prevents spec-code drift.

### "My spec is getting too long and complex"

**Diagnosis**: Feature may be too large, or spec includes unnecessary detail.

**Solution**:
1. Consider breaking feature into smaller sub-features
2. Remove any implementation details that Claude Code can infer
3. Focus on "what" not "how" (unless "how" is critical)
4. Use references to other specs for shared functionality
5. Keep Phase I scope appropriate—save advanced features for later phases

### "Implementation works but violates Phase I constraints"

**Diagnosis**: Spec didn't explicitly enforce Phase I constraints.

**Solution**:
1. Add Phase I constraints to Constitution if not already present
2. Reference Constitution in spec's Technical Constraints section
3. Explicitly state: "Use in-memory storage only (no external DB)"
4. Explicitly state: "Implement console interface (no GUI)"
5. Regenerate with constraint-aware spec

### "Different runs of Claude Code produce different implementations"

**Diagnosis**: Spec is not deterministic—has ambiguities allowing multiple valid interpretations.

**Solution**:
1. Identify what varies between implementations
2. Make spec more precise in those areas
3. Specify exact algorithms, not just outcomes (if order/method matters)
4. Provide explicit examples showing expected behavior
5. Remove language like "appropriate", "reasonable", "good" and replace with specific criteria

## Resources

### Templates (in `assets/`)
- `constitution-template.md`: Project Constitution template
- `spec-template.md`: Feature specification template
- `checklist-review.md`: Specification quality checklist

### Reference Documentation (in `references/`)
- `phase1-learning-objectives.md`: Complete guide to Phase I skills and best practices
- `specifyplus-methodology.md`: Spec-Kit Plus documentation and workflow

### Key Files to Read

**For comprehensive understanding**:
1. Read `references/phase1-learning-objectives.md` (covers all Phase I concepts)
2. Read `references/specifyplus-methodology.md` (Spec-Kit Plus workflow)
3. Use templates in `assets/` for creating Constitution and Specs
4. Use `assets/checklist-review.md` before implementation

## Best Practices

### Specification Writing
1. **Be exhaustively clear**: If you can imagine multiple interpretations, add clarity
2. **Provide exact text**: Don't say "display error", say "display: 'Error: [exact message]'"
3. **Cover all branches**: Every if/else in code should be specified
4. **Include examples**: Show sample inputs, outputs, edge cases
5. **Think adversarially**: How could this be misunderstood or broken?

### Working with Claude Code
1. **Provide complete context**: Constitution + relevant specs
2. **Use SpecifyPlus commands**: `/sp.constitution`, `/sp.spec`, `/sp.implement`
3. **Review generated code**: Always verify against spec
4. **Iterate via specs**: Refine spec if implementation doesn't match intent
5. **Maintain discipline**: Resist manual code edits

### Project Management
1. **Start with Constitution**: Establish principles before any features
2. **One feature at a time**: Complete, test, refine before moving to next
3. **Document revisions**: Track why specs changed
4. **Reference Constitution**: Ensure every spec aligns with principles
5. **Plan for extensibility**: Design Phase I foundation for future phases

### Learning and Growth
1. **Review past specs**: Learn from what worked and what didn't
2. **Seek feedback**: Have peers/mentors review specs
3. **Study examples**: Look at successful specs from others
4. **Iterate fearlessly**: Refining specs is expected and encouraged
5. **Reflect on process**: What made specs better? What caused issues?

## Success Metrics

By end of Phase I, students should demonstrate:

### Technical Skills
- Write comprehensive specs for Python applications
- Design in-memory state management
- Create intuitive console interfaces
- Implement robust input validation

### Spec-Driven Development Skills
- Write clear, unambiguous specifications
- Use Claude Code effectively for implementation
- Maintain "no manual coding" discipline
- Debug via spec refinement, not code edits

### Software Engineering Practices
- Design modular, maintainable systems
- Separate concerns (data, logic, interface)
- Ensure traceability between specs and code
- Think systematically about architecture

### Problem-Solving Skills
- Translate requirements into specs
- Design extensible foundations
- Anticipate edge cases and errors
- Refine iteratively based on feedback

## Conclusion

Phase I spec-driven development is about mastering the art of **thinking in specifications**. The goal is not to become a faster Python coder—it's to become a better system designer, requirement analyzer, and specification writer.

These skills are increasingly valuable in an AI-augmented world where the ability to clearly communicate intent to AI tools determines success.

**Remember**: Code is temporary. Specifications are the lasting artifact. Invest in writing specs that generate great code, and you'll build great software.

For detailed learning objectives, best practices, and examples, see `references/phase1-learning-objectives.md`