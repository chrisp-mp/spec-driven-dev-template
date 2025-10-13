---
# Jira/Confluence Metadata
confluence:
  space: HSBCSPEC              # Confluence space key
  parent: Technical Patterns      # Parent page title
  labels: [pattern, best-practice, technical]   # Page labels

jira:
  project: HSBC                 # Jira project key
  issue_type: Task              # Issue type
  components: [Documentation]   # Components
  labels: [pattern, documentation]   # Issue labels

# Document Metadata
title: "Pattern: [Pattern Name]"
status: approved                # draft, in-review, approved, deprecated
version: 1.0
author: [Your Name]
created: 2025-10-07
last_updated: 2025-10-07
reviewers: []                   # List of reviewer names
related_docs:
  - specifications/technical-patterns/[related-pattern]
  - specifications/architecture/system-overview
---

# Pattern: [Pattern Name]

## Overview

<!-- Brief 2-3 sentence description of this pattern -->

[Description of what this pattern is and what problem it solves.]

**Pattern Type:** Architectural / Design / Implementation / Integration
**Maturity:** Experimental / Recommended / Required / Deprecated

---

## Intent and Purpose

<!-- What is this pattern for? What problem does it solve? -->

### Problem

[Detailed description of the problem this pattern addresses. Include context and common pain points.]

### Solution

[High-level description of how this pattern solves the problem.]

### Benefits

- Benefit 1 - [Description]
- Benefit 2 - [Description]
- Benefit 3 - [Description]

---

## When to Use This Pattern

<!-- Under what circumstances should this pattern be applied? -->

### Use Cases

**✅ Good fit when:**
- Scenario 1 - [Description]
- Scenario 2 - [Description]
- Scenario 3 - [Description]

**❌ Not appropriate when:**
- Scenario 1 - [Description]
- Scenario 2 - [Description]
- Scenario 3 - [Description]

### Prerequisites

<!-- What must be in place before using this pattern? -->

- Prerequisite 1
- Prerequisite 2
- Prerequisite 3

---

## Pattern Description

### Structure

<!-- Describe the components and their relationships -->

**Components:**
- **Component 1:** [Role and responsibility]
- **Component 2:** [Role and responsibility]
- **Component 3:** [Role and responsibility]

**Relationships:**
- Component 1 → Component 2: [Nature of relationship]
- Component 2 → Component 3: [Nature of relationship]

### Diagram

<!-- Include architecture or sequence diagrams -->

```
[ASCII diagram or link to diagram file]

┌─────────────┐         ┌─────────────┐
│  Component1 │────────>│  Component2 │
└─────────────┘         └─────────────┘
      │                        │
      │                        │
      v                        v
┌─────────────┐         ┌─────────────┐
│  Component3 │────────>│  Component4 │
└─────────────┘         └─────────────┘
```

### Workflow

<!-- Describe the typical flow when using this pattern -->

1. Step 1 - [Description]
2. Step 2 - [Description]
3. Step 3 - [Description]
4. Step 4 - [Description]

---

## Implementation

### Code Example

<!-- Provide concrete implementation examples -->

#### Python Example

```python
"""
Example implementation in Python
"""

from typing import Protocol, Optional
import logging

logger = logging.getLogger(__name__)


class ExampleInterface(Protocol):
    """Define the interface for this pattern."""

    def method_one(self, param: str) -> bool:
        """Do something with param."""
        ...

    def method_two(self) -> Optional[dict]:
        """Return some data."""
        ...


class ConcreteImplementation:
    """Concrete implementation of the pattern."""

    def __init__(self, config: dict):
        self.config = config
        self._state = {}

    def method_one(self, param: str) -> bool:
        """
        Implementation of method_one.

        Args:
            param: Description of parameter

        Returns:
            True if successful, False otherwise
        """
        try:
            # Implementation logic here
            logger.info(f"Processing {param}")
            self._state[param] = "processed"
            return True
        except Exception as e:
            logger.error(f"Error processing {param}: {e}")
            return False

    def method_two(self) -> Optional[dict]:
        """
        Implementation of method_two.

        Returns:
            Current state or None if not initialized
        """
        return self._state if self._state else None


# Usage example
def main():
    config = {"setting1": "value1", "setting2": "value2"}
    impl = ConcreteImplementation(config)

    if impl.method_one("test_data"):
        result = impl.method_two()
        print(f"Result: {result}")


if __name__ == "__main__":
    main()
```

#### TypeScript Example

```typescript
/**
 * Example implementation in TypeScript
 */

interface ExampleInterface {
  methodOne(param: string): Promise<boolean>;
  methodTwo(): Record<string, any> | null;
}

interface Config {
  setting1: string;
  setting2: string;
}

class ConcreteImplementation implements ExampleInterface {
  private config: Config;
  private state: Record<string, string> = {};

  constructor(config: Config) {
    this.config = config;
  }

  async methodOne(param: string): Promise<boolean> {
    try {
      console.log(`Processing ${param}`);
      this.state[param] = "processed";
      return true;
    } catch (error) {
      console.error(`Error processing ${param}:`, error);
      return false;
    }
  }

  methodTwo(): Record<string, any> | null {
    return Object.keys(this.state).length > 0 ? this.state : null;
  }
}

// Usage example
async function main() {
  const config: Config = {
    setting1: "value1",
    setting2: "value2",
  };

  const impl = new ConcreteImplementation(config);

  if (await impl.methodOne("test_data")) {
    const result = impl.methodTwo();
    console.log("Result:", result);
  }
}

main();
```

### Configuration

<!-- Configuration requirements for this pattern -->

**Required Configuration:**
```yaml
pattern_config:
  setting1: "value1"
  setting2: "value2"
  optional_setting: "default_value"
```

**Environment Variables:**
```bash
PATTERN_SETTING1=value1
PATTERN_SETTING2=value2
```

### Dependencies

<!-- What libraries or services are required? -->

**Python Dependencies:**
```txt
library1>=1.0.0
library2>=2.5.0
```

**TypeScript Dependencies:**
```json
{
  "dependencies": {
    "library1": "^1.0.0",
    "library2": "^2.5.0"
  }
}
```

---

## Real-World Examples

<!-- Link to actual implementations in the codebase -->

### Example 1: [Use Case Name]

**Location:** `src/modules/[path]`
**Description:** [How this pattern is used in this context]
**Key Points:**
- Point 1
- Point 2
- Point 3

### Example 2: [Use Case Name]

**Location:** `src/modules/[path]`
**Description:** [How this pattern is used in this context]
**Key Points:**
- Point 1
- Point 2
- Point 3

---

## Testing Strategy

### Unit Testing

<!-- How to test this pattern -->

```python
import pytest
from module import ConcreteImplementation


def test_method_one_success():
    """Test successful execution of method_one."""
    config = {"setting1": "value1", "setting2": "value2"}
    impl = ConcreteImplementation(config)

    result = impl.method_one("test_data")

    assert result is True
    assert impl.method_two()["test_data"] == "processed"


def test_method_one_failure():
    """Test error handling in method_one."""
    config = {"setting1": "value1", "setting2": "value2"}
    impl = ConcreteImplementation(config)

    result = impl.method_one(None)  # Should handle gracefully

    assert result is False
```

### Integration Testing

<!-- How to test integration with other components -->

```python
def test_integration_with_external_service():
    """Test pattern integration with external service."""
    # Setup
    config = {"api_url": "http://test-api.example.com"}
    impl = ConcreteImplementation(config)

    # Execute
    result = impl.method_one("integration_test")

    # Verify
    assert result is True
    # Add more assertions
```

---

## Common Pitfalls and Anti-Patterns

<!-- What mistakes should be avoided? -->

### Pitfall 1: [Name]

**Problem:** [Description of the problem]

**Example (Wrong):**
```python
# Bad implementation
def bad_example():
    # This is wrong because...
    pass
```

**Solution:**
```python
# Correct implementation
def good_example():
    # This is correct because...
    pass
```

### Pitfall 2: [Name]

**Problem:** [Description of the problem]

**Example (Wrong):**
```python
# Bad implementation
def another_bad_example():
    # This is wrong because...
    pass
```

**Solution:**
```python
# Correct implementation
def another_good_example():
    # This is correct because...
    pass
```

---

## Performance Considerations

<!-- Performance implications of this pattern -->

### Benchmarks

**Expected Performance:**
- Metric 1: [Value]
- Metric 2: [Value]
- Metric 3: [Value]

### Optimization Tips

- Tip 1 - [Description]
- Tip 2 - [Description]
- Tip 3 - [Description]

### Scalability

- **Horizontal Scaling:** [How the pattern scales horizontally]
- **Vertical Scaling:** [How the pattern scales vertically]
- **Limitations:** [Any scaling limitations]

---

## Security Considerations

<!-- Security implications and best practices -->

### Security Best Practices

1. **Best Practice 1:** [Description]
   - Implementation: [How to implement]
   - Rationale: [Why this is important]

2. **Best Practice 2:** [Description]
   - Implementation: [How to implement]
   - Rationale: [Why this is important]

### Common Security Issues

- **Issue 1:** [Description and mitigation]
- **Issue 2:** [Description and mitigation]

---

## Alternatives and Related Patterns

<!-- What other patterns solve similar problems? -->

### Alternative Pattern 1: [Name]

**When to use instead:**
- Scenario 1
- Scenario 2

**Trade-offs:**
- Pro: [Advantage]
- Con: [Disadvantage]

### Related Pattern 1: [Name]

**Relationship:** [How these patterns relate]
**Use together when:** [Description]

---

## Migration Guide

<!-- How to adopt this pattern in existing code -->

### From Legacy Approach

**Before:**
```python
# Legacy implementation
def legacy_approach():
    # Old way of doing things
    pass
```

**After:**
```python
# New pattern-based implementation
def pattern_based_approach():
    # New way using the pattern
    pass
```

### Migration Steps

1. **Step 1:** [Description]
   - Actions: [What to do]
   - Verification: [How to verify]

2. **Step 2:** [Description]
   - Actions: [What to do]
   - Verification: [How to verify]

3. **Step 3:** [Description]
   - Actions: [What to do]
   - Verification: [How to verify]

---

## References and Further Reading

### Internal Resources

- [Link to related ADR]
- [Link to related feature spec]
- [Link to architecture documentation]

### External Resources

- [Link to authoritative source]
- [Link to research paper]
- [Link to blog post or tutorial]

### Books and Articles

- [Book/Article title] - [Author] - [Why it's relevant]

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-07 | [Name] | Initial documentation |

---

## Feedback and Questions

<!-- Track questions and feedback about this pattern -->

**Have questions or suggestions?**
- Open an issue: [Link to issue tracker]
- Contact: [Pattern owner email/Slack]

**Common Questions:**

**Q: [Common question]?**
A: [Answer]

**Q: [Common question]?**
A: [Answer]
