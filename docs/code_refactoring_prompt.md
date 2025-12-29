# Code Refactoring Assistant Implementation Prompt

## System Overview
Create an intelligent code refactoring assistant that uses the Memento framework's case-based memory system to learn from refactoring experiences and improve code quality recommendations over time.

## Core Architecture

### State Representation
Define a comprehensive state schema that captures:

**Code Metrics:**
- Function length (lines of code)
- Cyclomatic complexity score
- Parameter count
- Nesting depth
- Duplicate code percentage
- Code smell indicators (long parameter lists, feature envy, data clumps)

**Context Information:**
- Programming language
- File type and framework context
- Function/class role (utility, business logic, data access)
- Existing test coverage percentage
- Dependencies and coupling metrics

**Codebase Conventions:**
- Naming patterns observed
- Architectural patterns in use
- Team-specific style preferences
- Performance requirements context

### Action Schema
Structure refactoring actions as:

**Refactoring Type:**
- Extract Method
- Extract Class
- Inline Method
- Move Method
- Replace Conditional with Polymorphism
- Introduce Parameter Object
- Remove Duplicate Code

**Specific Parameters:**
- Target lines for extraction
- New method/class names following conventions
- Parameter reorganization details
- Design pattern application specifics

**Implementation Approach:**
- Automated vs manual suggestion
- Confidence level (0-1 scale)
- Alternative approaches considered

### Reward Calculation
Implement multi-factor reward scoring:

**Primary Metrics (60% weight):**
- Test suite pass rate after refactoring
- Code complexity reduction percentage
- Code coverage maintenance/improvement
- Performance impact measurement

**Secondary Metrics (30% weight):**
- Code readability score improvement
- Maintainability index change
- Coupling/cohesion metrics
- Documentation quality enhancement

**Developer Feedback (10% weight):**
- Acceptance/rejection of suggestions
- Manual modifications to suggestions
- Long-term code evolution patterns

## Implementation Requirements

### Background Monitoring System
Create a non-intrusive monitoring component that:

**File System Integration:**
- Monitor specific project directories
- Track file modifications with timestamps
- Identify code commits and changes
- Respect .gitignore and privacy settings

**Code Analysis Pipeline:**
- Parse code files using language-specific ASTs
- Calculate complexity metrics in real-time
- Identify code smell patterns
- Maintain baseline quality metrics

**Privacy-First Design:**
- Process code locally without external transmission
- Anonymize sensitive data (API keys, credentials)
- Allow user control over monitoring scope
- Provide opt-out mechanisms for sensitive files

### Learning Integration

**Case Generation:**
- Capture before/after code states
- Record refactoring actions taken
- Measure outcome metrics
- Store context and environmental factors

**Memory Retrieval:**
- Find similar code patterns in case bank
- Identify successful refactoring approaches
- Weight suggestions by historical success
- Adapt to project-specific conventions

**Continuous Improvement:**
- Update confidence scores based on outcomes
- Learn from developer feedback patterns
- Adjust to evolving codebase standards
- Identify anti-patterns to avoid

### User Interaction Design

**Suggestion Delivery:**
- IDE integration via plugin/extension
- Configurable notification timing
- Severity-based prioritization
- Batch suggestions for review sessions

**Feedback Collection:**
- Simple accept/reject mechanisms
- Detailed feedback forms for complex cases
- Performance impact reporting
- Long-term satisfaction tracking

**Control Interface:**
- Monitoring scope configuration
- Suggestion frequency adjustment
- Privacy settings management
- Case bank inspection and cleanup

## Technical Specifications

### Code Quality Metrics
Implement language-specific analyzers for:

**Python:**
- Pylint/Flake8 integration
- McCabe complexity analysis
- PEP 8 compliance checking
- Import organization assessment

**JavaScript/TypeScript:**
- ESLint rule evaluation
- Cyclomatic complexity measurement
- Bundle size impact analysis
- TypeScript strict mode compliance

**Java:**
- Checkstyle integration
- PMD rule evaluation
- SpotBugs analysis
- SOLID principles assessment

### Database Schema
Extend the existing case memory system with:

**Code Context Table:**
- Language and framework information
- Project-specific conventions
- Team preferences and standards
- Historical quality trends

**Refactoring Patterns:**
- Pattern name and description
- Applicability conditions
- Success rate by context
- Parameter optimization data

**Performance Tracking:**
- Execution time measurements
- Memory usage changes
- Build time impacts
- Runtime performance effects

### Integration Points

**Version Control:**
- Git hook integration for commit analysis
- Branch-specific suggestion tracking
- Merge conflict pattern learning
- Code review integration support

**Testing Frameworks:**
- JUnit/pytest/Jest integration
- Coverage report analysis
- Test execution time tracking
- Flaky test identification

**CI/CD Pipeline:**
- Build failure pattern analysis
- Deployment impact assessment
- Performance regression detection
- Quality gate integration

## Success Metrics

### Short-term (1-3 months):
- Suggestion accuracy rate above 70%
- Developer acceptance rate above 40%
- Code complexity reduction of 15% average
- Zero privacy or security incidents

### Medium-term (3-6 months):
- Personalized suggestions based on developer patterns
- Project-specific convention learning
- Integration with popular IDEs
- Community case sharing (anonymized)

### Long-term (6+ months):
- Cross-project pattern transfer
- Advanced refactoring automation
- Team productivity impact measurement
- Industry best practice emergence

## Risk Mitigation

**Privacy Protection:**
- Local-only processing by default
- Encrypted case storage
- Anonymization of sensitive patterns
- User consent for any data sharing

**Developer Experience:**
- Gradual introduction of suggestions
- Easy disable/configuration options
- Non-blocking workflow integration
- Respectful interruption patterns

**Technical Safety:**
- Rollback mechanisms for automated changes
- Comprehensive testing before suggestions
- Version control integration safety
- Performance impact monitoring

## Implementation Phases

**Phase 1: Core Analysis Engine**
- Basic code metrics calculation
- Simple refactoring pattern detection
- Local case storage implementation
- Command-line interface development

**Phase 2: Learning Integration**
- Memento framework case memory integration
- Reward calculation implementation
- Basic suggestion ranking
- Simple feedback collection

**Phase 3: Developer Experience**
- IDE plugin development
- Background monitoring implementation
- User interface design
- Privacy controls implementation

**Phase 4: Advanced Features**
- Cross-project learning
- Team collaboration features
- Advanced pattern recognition
- Performance optimization

This implementation should create a practical, privacy-respecting code refactoring assistant that genuinely learns and improves from developer interactions while respecting workflow and security requirements.