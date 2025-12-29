# Memento Framework - Task Demonstration Guide

## Overview

This guide demonstrates how to use the Memento framework for various professional tasks, showcasing the memory-based learning capabilities across different domains. Each section includes practical examples with expected learning outcomes.

## Prerequisites

```bash
# Enable memory system
export USE_HYBRID_PLANNER=true

# Verify system status
python -c "from case_storage import CaseStorage; print(f'Starting cases: {len(CaseStorage().cases)}')"
```

## Web Research Tasks

### Basic Information Gathering

**Task 1: Current Events Research**
```bash
python agent.py -q "Find the latest information about renewable energy adoption rates globally" -f ""
```

**Expected Behavior:**
- Uses search tools to find current data
- Applies web crawling for detailed information
- Stores research methodology as a case
- Future research queries benefit from established patterns

**Task 2: Competitive Analysis**
```bash
python agent.py -q "Research the top 5 AI companies and their recent product launches" -f ""
```

**Learning Outcomes:**
- Develops search strategy patterns
- Learns to structure competitive analysis
- Builds template for company research

### Advanced Research Projects

**Task 3: Market Research with Data Compilation**
```bash
python agent.py -q "Create a comprehensive report on the electric vehicle market including sales data, key players, and growth projections" -f ""
```

**Case Memory Benefits:**
- Retrieves previous research methodologies
- Applies learned report structuring patterns
- Combines multiple data sources effectively

**Task 4: Academic Research**
```bash
python agent.py -q "Research the current state of quantum computing development and create a technical summary" -f ""
```

**Progressive Learning:**
- Builds on previous technical research approaches
- Develops domain-specific search strategies
- Improves technical writing patterns

## Application Development Tasks

### Basic Programming Projects

**Task 5: Web Application Foundation**
```bash
python agent.py -q "Create a basic Flask web application with user authentication and a simple dashboard" -f ""
```

**Memory Development:**
- Stores web framework patterns
- Learns authentication implementation strategies
- Builds reusable code templates

**Task 6: API Development**
```bash
python agent.py -q "Build a REST API for a task management system with CRUD operations" -f ""
```

**Learning Progression:**
- Applies previous web development patterns
- Enhances API design knowledge
- Develops testing strategies

### Advanced Development Projects

**Task 7: Full-Stack Application**
```bash
python agent.py -q "Create a complete e-commerce application with React frontend and Node.js backend" -f ""
```

**Case Utilization:**
- Combines learned frontend and backend patterns
- Applies previous authentication and API designs
- Scales architectural knowledge

**Task 8: Microservices Architecture**
```bash
python agent.py -q "Design a microservices architecture for a social media platform with user service, post service, and notification service" -f ""
```

**Memory Benefits:**
- Leverages accumulated architectural patterns
- Applies learned API design principles
- Builds on previous database design experience

## Data Analysis Tasks

### Basic Analysis Projects

**Task 9: CSV Data Analysis**
```bash
# First, create sample data
python agent.py -q "Create a sample sales dataset in CSV format with 1000 records" -f ""

# Then analyze it
python agent.py -q "Analyze the sales data to identify trends, top products, and seasonal patterns" -f "sales_data.csv"
```

**Learning Development:**
- Establishes data preprocessing patterns
- Develops visualization strategies
- Builds statistical analysis approaches

**Task 10: Financial Data Analysis**
```bash
python agent.py -q "Analyze stock price data for Apple, Google, and Microsoft over the last year and identify correlation patterns" -f ""
```

**Case Memory Growth:**
- Applies previous data analysis patterns
- Enhances financial analysis techniques
- Develops comparative analysis methods

### Advanced Analytics Projects

**Task 11: Predictive Modeling**
```bash
python agent.py -q "Build a machine learning model to predict customer churn based on usage patterns" -f ""
```

**Memory Application:**
- Uses established data preprocessing patterns
- Applies learned feature engineering techniques
- Leverages previous model evaluation strategies

**Task 12: Business Intelligence Dashboard**
```bash
python agent.py -q "Create an interactive dashboard showing key business metrics with filtering and drill-down capabilities" -f ""
```

**Advanced Learning:**
- Combines data analysis and web development patterns
- Integrates visualization and interaction design
- Applies learned user experience principles

## Document Processing Tasks

### Content Analysis

**Task 13: Document Summarization**
```bash
python agent.py -q "Process a research paper and create a structured executive summary with key findings" -f "research_paper.pdf"
```

**Pattern Development:**
- Learns document structure recognition
- Develops summarization strategies
- Builds citation and reference handling

**Task 14: Multi-Document Analysis**
```bash
python agent.py -q "Compare and contrast three different policy documents and identify common themes" -f ""
```

**Memory Enhancement:**
- Applies document processing patterns
- Develops comparative analysis frameworks
- Builds synthesis methodologies

### Content Generation

**Task 15: Technical Documentation**
```bash
python agent.py -q "Create comprehensive API documentation for the task management REST API we built earlier" -f ""
```

**Case Retrieval:**
- References previous API development cases
- Applies learned documentation standards
- Uses established technical writing patterns

## Creative and Design Tasks

### Content Creation

**Task 16: Marketing Content**
```bash
python agent.py -q "Create a complete marketing campaign for a new productivity app including landing page copy, email sequences, and social media posts" -f ""
```

**Learning Expansion:**
- Develops content strategy patterns
- Builds brand voice consistency
- Creates reusable marketing templates

**Task 17: Educational Content**
```bash
python agent.py -q "Design a complete online course curriculum for learning Python programming from beginner to intermediate level" -f ""
```

**Memory Integration:**
- Combines educational and programming knowledge
- Applies learned curriculum design principles
- Builds progressive learning frameworks

## Complex Integration Tasks

### Multi-Domain Projects

**Task 18: Business Automation System**
```bash
python agent.py -q "Create an automated business reporting system that gathers data from multiple sources, performs analysis, and generates weekly executive reports" -f ""
```

**Advanced Case Utilization:**
- Integrates web research, data analysis, and automation patterns
- Combines multiple learned skill sets
- Demonstrates sophisticated planning capabilities

**Task 19: AI-Powered Application**
```bash
python agent.py -q "Build an intelligent document processing system that can automatically categorize, extract key information, and generate summaries from uploaded documents" -f ""
```

**Memory Synthesis:**
- Combines document processing, ML, and web development cases
- Applies accumulated architectural knowledge
- Demonstrates advanced pattern recognition

### Enterprise-Level Solutions

**Task 20: Complete Business Solution**
```bash
python agent.py -q "Design and implement a complete customer relationship management system with lead tracking, communication history, sales pipeline, and analytics dashboard" -f ""
```

**Maximum Learning Demonstration:**
- Utilizes all accumulated case knowledge
- Combines multiple domain expertise areas
- Shows sophisticated system design capabilities

## Learning Progress Verification

### Analyze Memory Growth
```bash
# Check case accumulation after each task category
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
print(f'Total cases: {len(cs.cases)}')

# Analyze by domain
domains = {'research': 0, 'development': 0, 'analysis': 0, 'creative': 0}
for case in cs.cases:
    query = case.state.query.lower()
    if any(word in query for word in ['research', 'find', 'search']):
        domains['research'] += 1
    elif any(word in query for word in ['create', 'build', 'develop', 'api']):
        domains['development'] += 1
    elif any(word in query for word in ['analyze', 'data', 'model']):
        domains['analysis'] += 1
    else:
        domains['creative'] += 1

print('Domain distribution:', domains)
print(f'Success rate: {sum(1 for c in cs.cases if c.reward > 0.5) / len(cs.cases) * 100:.1f}%')
"
```

### Performance Improvement Tracking
```bash
# Compare execution efficiency
python -c "
from case_storage import CaseStorage
import statistics

cs = CaseStorage()
if len(cs.cases) >= 10:
    early_cases = cs.cases[:5]
    recent_cases = cs.cases[-5:]
    
    early_avg = statistics.mean(case.reward for case in early_cases)
    recent_avg = statistics.mean(case.reward for case in recent_cases)
    
    print(f'Early cases average reward: {early_avg:.2f}')
    print(f'Recent cases average reward: {recent_avg:.2f}')
    print(f'Improvement: {(recent_avg - early_avg) * 100:.1f}%')
"
```

## Expected Learning Outcomes

### After Web Research Tasks (Tasks 1-4)
- Developed search strategy patterns
- Learned information synthesis techniques
- Built report structuring templates
- Enhanced source evaluation skills

### After Development Tasks (Tasks 5-8)
- Accumulated code architecture patterns
- Developed API design principles
- Built reusable component libraries
- Enhanced testing and deployment strategies

### After Analysis Tasks (Tasks 9-12)
- Established data processing workflows
- Developed visualization standards
- Built predictive modeling frameworks
- Created business intelligence templates

### After Integration Tasks (Tasks 18-20)
- Demonstrated cross-domain knowledge transfer
- Applied complex system design patterns
- Showed sophisticated planning capabilities
- Exhibited advanced problem-solving skills

## Memory System Benefits Demonstration

### Pattern Recognition
As you progress through tasks, the system should demonstrate:
- Faster initial planning for similar tasks
- More sophisticated solution approaches
- Better integration of multiple skill areas
- Improved quality in deliverables

### Knowledge Transfer
The memory system enables:
- Application of web research skills to development tasks
- Use of analysis patterns in business solutions
- Integration of creative and technical approaches
- Cross-pollination of methodologies

### Continuous Improvement
Each task builds upon previous experiences:
- Refined methodologies
- Enhanced quality standards
- Improved efficiency
- Better problem decomposition

## Best Practices for Task Execution

### 1. Start Simple, Build Complex
Begin with foundational tasks in each domain before attempting integration projects.

### 2. Provide Feedback
Rate the quality of results to improve reward calculation:
```bash
# After each task, optionally provide feedback
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
if cs.cases:
    print('Consider the quality of the last result and how it could be improved')
"
```

### 3. Monitor Learning Progress
Regularly check case accumulation and success rates to verify system learning.

### 4. Experiment with Variations
Try similar tasks with different requirements to test knowledge transfer.

This demonstration guide shows how the Memento framework's memory-based learning enables continuous improvement across diverse professional tasks, with each experience building upon previous knowledge without traditional model training.