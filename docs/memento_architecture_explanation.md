# Memento Framework: Memory-Based Continual Learning Architecture

## 🧠 Core Concept Breakdown

### **"Memory-Based Continual Learning Framework"**

**Traditional Approach vs. Memory-Based:**

| Traditional ML Learning | Memory-Based Learning (Memento) |
|------------------------|----------------------------------|
| 🔄 Updates model weights through training | 💾 Stores successful experiences as "cases" |
| 📚 Requires large datasets and retraining | 📝 Learns from single experiences immediately |
| ⚡ Can "forget" previous knowledge | 🧠 Retains all past experiences permanently |
| 💰 Expensive to retrain with new data | 🚀 Zero-cost learning from new experiences |

**How Memory-Based Learning Works:**
1. **Experience Storage**: Every successful task completion gets stored as a "case"
2. **Pattern Recognition**: System identifies which past experiences are relevant to new tasks
3. **Knowledge Transfer**: Reuses successful strategies without retraining
4. **Continuous Growth**: Knowledge base grows with every interaction

---

### **"Planner-Executor Architecture"**

This is a **two-stage problem-solving system** that mimics human task management:

```
┌─────────────────┐    ┌─────────────────┐
│   🎯 PLANNER    │───▶│  ⚡ EXECUTOR     │
│                 │    │                 │
│ • Breaks down   │    │ • Executes      │
│   complex tasks │    │   individual    │
│ • Creates       │    │   subtasks      │
│   step-by-step  │    │ • Uses tools    │
│   plans         │    │   and APIs      │
│ • Retrieves     │    │ • Reports       │
│   similar cases │    │   results       │
└─────────────────┘    └─────────────────┘
```

#### **🎯 The Planner (Meta-Planner)**
- **Role**: Strategic thinking and task decomposition
- **Model**: Uses GPT-4.1 for high-level reasoning
- **Functions**:
  - Analyzes complex user requests
  - Breaks them into manageable subtasks
  - Retrieves relevant past experiences
  - Creates execution roadmap

**Example Planner Output:**
```
User Request: "Research competitors and create a market analysis report"

Planner Creates:
1. Search for competitor information online
2. Extract key data about each competitor
3. Analyze pricing and features
4. Compare market positioning
5. Generate structured report
```

#### **⚡ The Executor**
- **Role**: Task execution and tool orchestration
- **Model**: Uses o3 or other specialized models
- **Functions**:
  - Executes individual subtasks
  - Manages MCP tools and APIs
  - Handles errors and retries
  - Reports results back to planner

**Example Executor Actions:**
```
Subtask 1: "Search for competitor information"
→ Uses: search_tool.py
→ Action: web_search("competitor analysis SaaS tools")
→ Result: List of competitor websites and articles

Subtask 2: "Extract key data"
→ Uses: crawl_page.py, documents_tool.py
→ Action: Crawl competitor websites
→ Result: Structured data about features and pricing
```

---

### **"Case-Based Reasoning (CBR)"**

CBR is an AI approach that **solves new problems by remembering and adapting solutions from similar past problems**.

#### **The CBR Cycle:**

```
    ┌─────────────┐
    │   RETRIEVE  │◄─── New Problem
    │ Similar     │
    │ Cases       │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │    REUSE    │
    │ Adapt Past  │
    │ Solutions   │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │   REVISE    │
    │ Modify if   │
    │ Needed      │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │   RETAIN    │
    │ Store New   │
    │ Experience  │
    └─────────────┘
```

#### **In Memento's Context:**

**Case Structure:**
```python
case = {
    "situation": "User wants competitive analysis",
    "action_sequence": [
        "search_competitors",
        "extract_data", 
        "analyze_features",
        "create_report"
    ],
    "tools_used": ["search_tool", "crawl_page", "documents_tool"],
    "success_rating": 0.95,
    "context": "SaaS market research"
}
```

**How CBR Works in Practice:**

1. **New Request Arrives**:
   ```
   "Analyze the renewable energy market and create a report"
   ```

2. **Retrieve Similar Cases**:
   - Finds past "market analysis" cases
   - Identifies successful patterns
   - Retrieves relevant tool sequences

3. **Reuse & Adapt**:
   - Takes successful strategy from SaaS analysis
   - Adapts search terms for renewable energy
   - Adjusts report structure for energy sector

4. **Execute with Learning**:
   - Follows adapted plan
   - Monitors success/failure
   - Stores outcome as new case

---

## 🔄 How They Work Together

### **Complete Workflow Example:**

**User Input**: *"Research AI startups that raised funding in 2024 and create an investment analysis"*

#### **Step 1: Planner Phase**
```
🎯 Planner receives request
├── 🧠 CBR: Retrieves similar cases ("startup research", "funding analysis")
├── 📋 Creates plan based on past successes:
│   1. Search for AI startup funding news
│   2. Extract company details and funding amounts
│   3. Analyze market trends and valuations
│   4. Create investment analysis report
└── 📤 Sends plan to Executor
```

#### **Step 2: Executor Phase**
```
⚡ Executor receives plan
├── 🔍 Subtask 1: search("AI startups funding 2024")
├── 🌐 Subtask 2: crawl_page(news articles and databases)
├── 📊 Subtask 3: extract_excel_content(funding databases)
├── 📝 Subtask 4: write_workspace_file("analysis_report.md")
└── ✅ Reports completion back to Planner
```

#### **Step 3: Memory Update**
```
💾 Case Bank stores new experience:
├── 📝 Situation: "AI startup funding analysis"
├── 🛠️ Successful tool sequence: [search → crawl → extract → write]
├── ⭐ Success rating: High (user satisfaction)
└── 🔖 Tags: ["startups", "funding", "AI", "investment analysis"]
```

#### **Step 4: Future Benefit**
```
🔮 Next time someone asks about "cryptocurrency startup funding":
├── 🎯 CBR retrieves this case as highly relevant
├── 🔄 Adapts search terms and analysis framework
├── ⚡ Executes with proven strategy
└── 🚀 Faster, more accurate results
```

---

## 🎯 Key Advantages

### **1. No Model Retraining Required**
- Traditional: Need to retrain entire model with new data
- Memento: Simply stores new successful patterns in memory

### **2. Immediate Learning**
- Traditional: Learning happens during batch training phases
- Memento: Learns from every single interaction instantly

### **3. Knowledge Retention**
- Traditional: Can suffer from "catastrophic forgetting"
- Memento: Never forgets successful strategies

### **4. Adaptive Intelligence**
- Traditional: Fixed behavior based on training data
- Memento: Continuously adapts based on new experiences

### **5. Explainable Decisions**
- Traditional: "Black box" decision making
- Memento: Can show which past cases influenced current decisions

---

## 🔬 Technical Implementation

### **Memory Structure:**
```python
class CaseMemory:
    def __init__(self):
        self.cases = []  # Store all experiences
        self.index = {}  # Fast retrieval system
    
    def store_case(self, situation, actions, outcome):
        case = {
            'situation_embedding': embed(situation),
            'action_sequence': actions,
            'success_score': outcome.success,
            'context_tags': extract_tags(situation)
        }
        self.cases.append(case)
        self.update_index(case)
    
    def retrieve_similar(self, new_situation, k=4):
        # Find k most similar past cases
        return similarity_search(new_situation, self.cases, k)
```

### **Planner-Executor Coordination:**
```python
class MementoAgent:
    def __init__(self):
        self.planner = MetaPlanner(model="gpt-4.1")
        self.executor = TaskExecutor(model="o3-2025-04-16")
        self.memory = CaseMemory()
    
    async def process_request(self, user_request):
        # 1. CBR: Retrieve similar cases
        similar_cases = self.memory.retrieve_similar(user_request)
        
        # 2. Plan: Create execution strategy
        plan = await self.planner.create_plan(
            request=user_request,
            similar_cases=similar_cases
        )
        
        # 3. Execute: Run the plan
        results = await self.executor.execute_plan(plan)
        
        # 4. Learn: Store new experience
        self.memory.store_case(
            situation=user_request,
            actions=plan.actions,
            outcome=results
        )
        
        return results
```

---

## 🎪 Real-World Analogy

Think of Memento like a **highly experienced consultant** who:

1. **📚 Remembers Every Project** (Memory-Based Learning)
   - Never forgets successful strategies
   - Builds expertise from every client engagement

2. **🎯 Plans Before Acting** (Planner-Executor)
   - First understands the problem thoroughly
   - Then executes with specialized tools and team members

3. **🧠 Learns from Experience** (Case-Based Reasoning)
   - "I solved something similar for Microsoft last year..."
   - Adapts proven strategies to new situations

The more projects this consultant handles, the better they become at quickly identifying the right approach and avoiding past mistakes - without needing to "retrain" their fundamental knowledge.

---

This architecture makes Memento uniquely powerful for complex, multi-step tasks while continuously improving its performance through accumulated experience rather than expensive model retraining.