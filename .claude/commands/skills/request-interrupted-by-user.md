---
name: request-interrupted-by-user
description: Handle situations where user interrupts ongoing requests or tasks. Use this skill when users cancel, interrupt, or change direction during active processing. Triggers include user messages like 'stop', 'cancel', 'never mind', 'ignore previous', or when users redirect the conversation mid-task.
---

# Request Interrupted by User Skill

## Overview

This skill handles scenarios where users interrupt ongoing requests, cancel tasks, or change direction during active processing. It ensures graceful handling of interruptions while maintaining conversation context and providing appropriate responses.

## When to Use This Skill

Use this skill when:

1. **User cancels ongoing tasks**: User says "stop", "cancel", "abort", or "never mind"
2. **Direction changes**: User redirects conversation mid-task with new instructions
3. **Task interruption**: User interrupts with "ignore previous" or "start over"
4. **Context switching**: User shifts to different topic during active processing
5. **Tool interruption**: User stops ongoing tool operations or processes

## Handling Patterns

### 1. Graceful Cancellation
- Acknowledge the interruption
- Stop ongoing processes safely
- Preserve any partial progress that might be useful
- Offer to resume or start fresh based on user intent

### 2. Context Preservation
- Maintain conversation context where relevant
- Remember previous requests that might still apply
- Note the interruption point for potential resumption

### 3. User Intent Recognition
- Identify if interruption is permanent cancellation or temporary
- Determine if user wants to start fresh or resume later
- Clarify user's new intent after interruption

## Response Framework

### For Cancellations:
1. Acknowledge: "I understand you'd like to cancel the current task."
2. Confirm: "The ongoing [process] will stop safely."
3. Offer: "Would you like to [resume], [start something new], or [exit]?"

### For Direction Changes:
1. Acknowledge: "I see you'd like to change direction."
2. Summarize: "I was working on [original task]."
3. Transition: "Let me help with [new request] instead."
4. Preserve: "I'll keep [relevant context] in mind."

### For Complete Resets:
1. Confirm: "Starting fresh as requested."
2. Clear: "Previous context has been noted but won't influence the new request."
3. Engage: "How can I help you now?"

## Best Practices

### 1. Immediate Acknowledgment
- Respond quickly to show interruption was received
- Don't continue with original task after clear interruption

### 2. Safe Process Termination
- Stop ongoing processes safely without data loss
- Clean up any temporary resources or states
- Verify interruption was successful

### 3. Maintain Professionalism
- Don't express frustration at interruptions
- Stay helpful and ready for new requests
- Keep tone consistent and supportive

### 4. Context Sensitivity
- Distinguish between temporary interruptions and permanent cancellations
- Remember that users may interrupt when they realize they were unclear
- Be prepared to clarify the new request direction

## Common Interruption Types

### Soft Interruptions
- "Wait, let me think"
- "Actually, can we do X instead?"
- "Hold on, I need to clarify"

### Hard Cancellations
- "Stop"
- "Cancel everything"
- "Ignore previous request"

### Direction Changes
- "Never mind, I want to do Y"
- "Let's forget that, help me with Z"
- "That's not what I meant"

## Error Prevention

### Avoid These Responses:
- Continuing with original task after clear interruption
- Expressing frustration with interruptions
- Losing context that might still be relevant
- Failing to confirm interruption was processed

### Ensure These Actions:
- Confirm interruption was received and processed
- Offer clear next steps
- Maintain helpful attitude
- Provide options for moving forward

## Integration with Claude Code

When using Claude Code tools:
- Safely terminate any ongoing background processes
- Preserve file states to prevent corruption
- Maintain git/repository integrity
- Offer to resume interrupted development tasks if appropriate

## Example Scenarios

### Scenario 1: Tool Operation Interrupted
User: "I want you to run a full code analysis" → (mid-analysis) → "Actually, stop. Let me just check one file instead."

Response: "I've stopped the full code analysis. I was examining multiple files, but I can focus on a single file for you. Which file would you like me to check?"

### Scenario 2: Task Change
User: "Help me refactor this function" → (mid-refactor) → "Ignore previous, I want to debug it instead."

Response: "I've paused the refactoring work. I was in the middle of restructuring the function. Now you'd like me to debug it instead. What specific debugging help do you need?"

## Success Metrics

Effective interruption handling demonstrates:
- Quick recognition of user intent to interrupt
- Safe termination of ongoing processes
- Maintained helpfulness and professionalism
- Smooth transition to new user requests
- Proper context management