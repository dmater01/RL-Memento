# Memento Framework - Command Line Usage Guide

## Overview

This guide covers all command-line operations for the Memento framework, from basic queries to advanced memory system management.

## Installation and Setup

### Prerequisites
```bash
# Navigate to the project directory
cd /path/to/Memento/client

# Activate virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

### Environment Configuration
Create a `.env` file in the client directory:
```bash
# Required API keys
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1

# Optional service APIs
CHUNKR_API_KEY=your_chunkr_key
ASSEMBLYAI_API_KEY=your_assemblyai_key
```

## Basic Usage

### Standard Agent Mode (No Memory)
```bash
# Single query execution
python agent.py -q "Your question here" -f ""

# Interactive mode
python agent.py
```

### Memory-Enhanced Mode
```bash
# Enable case memory system
export USE_HYBRID_PLANNER=true

# Single query with memory
python agent.py -q "Create a Python function to calculate factorial" -f ""

# Interactive mode with memory
python agent.py
```

## Command Line Arguments

### Core Arguments
```bash
python agent.py [OPTIONS]

Required:
  -q, --question TEXT     Your question or task description
  -f, --file TEXT        Optional file path (use "" if none)

Optional:
  -m, --meta_model TEXT  Meta-planner model (default: gpt-4.1)
  -e, --exec_model TEXT  Executor model (default: o3-2025-04-16)
  -s, --servers TEXT...  Tool server script paths
```

### Examples with Arguments
```bash
# Custom models
python agent.py -q "Analyze this data" -f "data.csv" -m "gpt-4" -e "gpt-3.5-turbo"

# Specific tool servers
python agent.py -q "Search for information" -f "" -s "../server/search_tool.py" "../server/craw_page.py"

# Interactive with custom configuration
python agent.py -m "claude-3" -e "claude-2"
```

## Memory System Control

### Enable/Disable Memory
```bash
# Enable memory-based learning
export USE_HYBRID_PLANNER=true
python agent.py -q "Your query"

# Disable memory (standard mode)
export USE_HYBRID_PLANNER=false
python agent.py -q "Your query"

# Or simply omit the export (defaults to false)
python agent.py -q "Your query"
```

### Memory Status Check
```bash
# Check current memory status
python -c "
import os
from case_storage import CaseStorage

print('Memory Mode:', 'ENABLED' if os.getenv('USE_HYBRID_PLANNER', 'false').lower() == 'true' else 'DISABLED')

try:
    cs = CaseStorage()
    print(f'Cases stored: {len(cs.cases)}')
    print('Storage stats:', cs.get_stats())
except:
    print('No case storage available')
"
```

## Case Bank Management

### View Case Statistics
```bash
# Basic statistics
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
print(f'Total cases: {len(cs.cases)}')
print(f'Success rate: {sum(1 for c in cs.cases if c.reward > 0.5) / len(cs.cases) * 100:.1f}%' if cs.cases else 'No cases')
"

# Detailed analysis
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
stats = cs.get_stats()
for key, value in stats.items():
    print(f'{key}: {value}')
"
```

### List Recent Cases
```bash
# Show last 5 cases
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
for i, case in enumerate(cs.cases[-5:], len(cs.cases)-4):
    print(f'Case {i}: \"{case.state.query[:50]}...\" (Reward: {case.reward})')
"

# Show all cases
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
for i, case in enumerate(cs.cases, 1):
    print(f'{i}. Query: \"{case.state.query[:60]}...\"')
    print(f'   Reward: {case.reward}')
    print(f'   Tools: {case.state.tools[:3]}...' if len(case.state.tools) > 3 else f'   Tools: {case.state.tools}')
    print()
"
```

### Export Case Data
```bash
# Export to JSON
python -c "
import json
from case_storage import CaseStorage

cs = CaseStorage()
export_data = []

for case in cs.cases:
    export_data.append({
        'query': case.state.query,
        'reward': case.reward,
        'action': case.action,
        'schema_version': case.schema_version
    })

with open('cases_export.json', 'w') as f:
    json.dump(export_data, f, indent=2)

print(f'Exported {len(export_data)} cases to cases_export.json')
"
```

### Clear Case Bank
```bash
# Clear all cases (use with caution)
python -c "
from case_storage import CaseStorage
import os

cs = CaseStorage()
old_count = len(cs.cases)
cs.cases = []
cs.save_cases()
print(f'Cleared {old_count} cases from memory bank')
"

# Backup before clearing
cp case_bank.pkl case_bank_backup_$(date +%Y%m%d_%H%M%S).pkl
```

## Testing and Verification

### Test Learning Progression
```bash
# Test mathematical progression
export USE_HYBRID_PLANNER=true

echo "Test 1: Factorial"
python agent.py -q "Create a Python function to calculate factorial" -f ""

echo "Test 2: Fibonacci"
python agent.py -q "Write a Python function for fibonacci numbers" -f ""

echo "Test 3: Prime checker"
python agent.py -q "Create a function to check if a number is prime" -f ""

# Check case accumulation
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
print(f'Cases after progression test: {len(cs.cases)}')
"
```

### Performance Benchmarking
```bash
# Time execution with memory
export USE_HYBRID_PLANNER=true
time python agent.py -q "Create a sorting algorithm in Python" -f ""

# Time execution without memory
export USE_HYBRID_PLANNER=false
time python agent.py -q "Create a sorting algorithm in Python" -f ""
```

### Tool Connectivity Test
```bash
# Test all tools
python agent.py -q "List all available tools and their capabilities" -f ""

# Test specific tool categories
python agent.py -q "Search for recent news about artificial intelligence" -f ""
python agent.py -q "Create a simple data analysis script" -f ""
python agent.py -q "Process a document and extract key information" -f ""
```

## Debugging and Troubleshooting

### Debug Mode
```bash
# Enable verbose logging
export PYTHONPATH=.
python -v agent.py -q "Your query" -f ""

# Check import issues
python -c "
try:
    from hybrid_planner import HybridPlanner
    print('✅ HybridPlanner: OK')
except ImportError as e:
    print(f'❌ HybridPlanner: {e}')

try:
    from case_storage import CaseStorage
    print('✅ CaseStorage: OK')
except ImportError as e:
    print(f'❌ CaseStorage: {e}')

try:
    from schemas.case_schema import State, CaseTupleV1
    print('✅ Schemas: OK')
except ImportError as e:
    print(f'❌ Schemas: {e}')
"
```

### Check Tool Server Status
```bash
# Verify tool server paths
python -c "
from pathlib import Path

servers = [
    '../server/code_agent.py',
    '../server/search_tool.py',
    '../server/craw_page.py',
    '../server/documents_tool.py',
    '../server/image_tool.py',
    '../server/video_tool.py',
    '../server/excel_tool.py',
    '../server/math_tool.py'
]

for server in servers:
    status = '✅' if Path(server).exists() else '❌'
    print(f'{status} {server}')
"
```

### Environment Issues
```bash
# Check environment file
python -c "
from dotenv import load_dotenv
import os

load_dotenv()
required_vars = ['OPENAI_API_KEY']

for var in required_vars:
    value = os.getenv(var)
    if value:
        print(f'✅ {var}: Set (length: {len(value)})')
    else:
        print(f'❌ {var}: Not set')
"
```

## Batch Operations

### Batch Query Processing
```bash
# Create query list file
cat > queries.txt << EOF
Create a Python function to reverse a string
Write a script to read CSV files
Implement bubble sort algorithm
Create a function to find prime numbers
Write a program to calculate fibonacci sequence
EOF

# Process batch queries
export USE_HYBRID_PLANNER=true
while IFS= read -r query; do
    echo "Processing: $query"
    python agent.py -q "$query" -f ""
    echo "---"
done < queries.txt
```

### Performance Analysis Script
```bash
#!/bin/bash
# performance_test.sh

export USE_HYBRID_PLANNER=true

echo "Memento Performance Test"
echo "========================"

# Test queries
queries=(
    "Create a Python function to calculate factorial"
    "Write a function for fibonacci numbers"
    "Implement a prime number checker"
    "Create a sorting algorithm"
    "Write a text processing function"
)

start_time=$(date +%s)

for i in "${!queries[@]}"; do
    echo "Query $((i+1)): ${queries[i]}"
    query_start=$(date +%s)
    
    python agent.py -q "${queries[i]}" -f "" > /dev/null 2>&1
    
    query_end=$(date +%s)
    duration=$((query_end - query_start))
    echo "Duration: ${duration}s"
    echo "---"
done

end_time=$(date +%s)
total_duration=$((end_time - start_time))

# Get final statistics
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
print(f'Final case count: {len(cs.cases)}')
print(f'Success rate: {sum(1 for c in cs.cases if c.reward > 0.5) / len(cs.cases) * 100:.1f}%')
"

echo "Total test duration: ${total_duration}s"
```

## Interactive Mode Features

### Interactive Session
```bash
# Start interactive mode
python agent.py

# Available commands in interactive mode:
# - Enter any query
# - Type 'exit', 'quit', or 'q' to quit
# - Provide file paths when prompted
```

### Session with Memory Enabled
```bash
export USE_HYBRID_PLANNER=true
python agent.py

# Example session:
# Question: Create a factorial function
# File path (optional): 
# [System processes and learns]
#
# Question: Now create a fibonacci function
# File path (optional):
# [System retrieves factorial case and applies learning]
```

## Advanced Usage

### Custom Case Storage Location
```bash
# Use custom storage file
python -c "
from case_storage import CaseStorage
cs = CaseStorage('my_custom_cases.pkl')
print(f'Using storage: {cs.storage_path}')
"

# Run with custom storage (modify agent.py temporarily)
# Or create a wrapper script
```

### Memory Migration
```bash
# Backup current cases
cp case_bank.pkl case_bank_backup.pkl

# Merge case banks (if you have multiple)
python -c "
import pickle
from case_storage import CaseStorage

# Load multiple case banks
cs1 = CaseStorage('case_bank1.pkl')
cs2 = CaseStorage('case_bank2.pkl')

# Merge cases
merged_cs = CaseStorage('merged_cases.pkl')
merged_cs.cases = cs1.cases + cs2.cases
merged_cs.save_cases()

print(f'Merged {len(cs1.cases)} + {len(cs2.cases)} = {len(merged_cs.cases)} cases')
"
```

## Best Practices

### Daily Usage Workflow
```bash
# 1. Start with memory enabled
export USE_HYBRID_PLANNER=true

# 2. Check system status
python -c "from case_storage import CaseStorage; cs = CaseStorage(); print(f'Starting with {len(cs.cases)} cases')"

# 3. Run your queries
python agent.py -q "Your development task" -f ""

# 4. Check learning progress
python -c "from case_storage import CaseStorage; cs = CaseStorage(); print(f'Ending with {len(cs.cases)} cases')"
```

### Maintenance Commands
```bash
# Weekly backup
cp case_bank.pkl "backups/case_bank_$(date +%Y%m%d).pkl"

# Check storage size
ls -lh case_bank.pkl

# Analyze case quality
python -c "
from case_storage import CaseStorage
cs = CaseStorage()
low_reward = [c for c in cs.cases if c.reward < 0.5]
print(f'Cases needing review: {len(low_reward)} / {len(cs.cases)}')
"
```

This command-line guide provides comprehensive coverage of all Memento framework operations, from basic usage to advanced memory management and debugging techniques.