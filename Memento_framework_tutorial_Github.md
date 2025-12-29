# Tutorial: Memento

Memento is an **innovative framework** for building AI agents that *learn from experience* without needing to retrain underlying large language models (LLMs). It uses a **Planner-Executor architecture** where a strategic Planner breaks down tasks and a tactical Executor uses a diverse **tool ecosystem** to solve them. By remembering past successful and failed attempts, Memento agents continually improve their performance on complex challenges.


## Visual Overview

```mermaid
flowchart TD
    A0["Memento Framework
"]
    A1["Planner-Executor Architecture
"]
    A2["MCP Tooling (FastMCP)
"]
    A3["HierarchicalClient
"]
    A4["MCP Tool Server (Generic)
"]
    A5["Code Interpreter Abstraction
"]
    A6["OpenAI Chat Backend
"]
    A7["Workspace Management (Code Agent)
"]
    A0 -- "Builds upon" --> A1
    A0 -- "Integrates" --> A2
    A1 -- "Implemented by" --> A3
    A1 -- "Utilizes" --> A2
    A2 -- "Defines protocol for" --> A4
    A2 -- "Connects" --> A3
    A3 -- "Orchestrates" --> A4
    A3 -- "Communicates via" --> A6
    A4 -- "Provides" --> A7
    A4 -- "Leverages" --> A5
    A4 -- "Uses LLM calls" --> A6
    A5 -- "Supports execution in" --> A7
    A6 -- "Services requests from" --> A3
    A7 -- "Manages execution via" --> A5
```

## Chapters

1. [Memento Framework
](01_memento_framework_.md)
2. [Planner-Executor Architecture
](02_planner_executor_architecture_.md)
3. [MCP Tooling (FastMCP)
](03_mcp_tooling__fastmcp__.md)
4. [HierarchicalClient
](04_hierarchicalclient_.md)
5. [MCP Tool Server (Generic)
](05_mcp_tool_server__generic__.md)
6. [OpenAI Chat Backend
](06_openai_chat_backend_.md)
7. [Code Interpreter Abstraction
](07_code_interpreter_abstraction_.md)
8. [Workspace Management (Code Agent)
](08_workspace_management__code_agent__.md)



# Chapter 1: Memento Framework

Welcome to the world of Memento! In this first chapter, we'll introduce you to the core idea behind Memento: how to build "smart" AI agents that learn and get better over time, just like you do, without needing a massive overhaul every time.

## The Smart Student Analogy: Learning Without Rereading Textbooks

Imagine you have a very smart student. This student is excellent at understanding new topics and has a good foundational knowledge (that's like a Large Language Model, or LLM, in AI terms).

Now, this student is given a series of complex problems to solve.
*   **Problem 1**: The student tries to solve it. Maybe they succeed, maybe they fail.
*   **Problem 2**: The student tries again, but this time, they remember what worked (and what didn't) from Problem 1. They use this experience to do better.
*   **Problem 3**: The student continues to learn from *all* their past attempts, becoming more efficient and accurate over time.

This smart student gets better not by having their "brain" completely re-wired or by re-reading all their textbooks from scratch for every new problem. Instead, they improve by **remembering experiences** and applying those lessons.

This is exactly what Memento helps AI agents do!

**The Problem Memento Solves:** Large Language Models (LLMs) are incredibly powerful, but making them learn continuously from new experiences has been a challenge. Traditionally, improving an LLM meant "re-training" it, which is very expensive and time-consuming. It's like asking our smart student to *forget everything* and re-read all their textbooks from page one just to learn a new trick! Memento offers a way for LLM agents to become smarter and more capable by simply *remembering* what they've done before.

## What is the Memento Framework?

The **Memento Framework** is the overall architecture, or "blueprint," for building these smart, learning LLM agents. It's designed so that your AI agents can improve from experience *without* needing to re-train the underlying LLMs.

Think of it as the complete system that allows our "smart student" to function. It provides the structure for:

1.  **Thinking and Planning (The Planner):** How does the student break down a big problem into smaller, manageable steps?
2.  **Taking Action (The Executor):** How does the student actually carry out those steps?
3.  **Remembering What Happened (Memory-Augmented Learning):** How does the student keep a "notebook" of successful (and failed) attempts to learn from?
4.  **Using Tools (Tool Ecosystem):** How does the student use a calculator, a dictionary, or search the internet to help solve problems?

Let's look at Memento's key features, which help solve the "smart student" problem:

*   **No LLM Weight Updates:** This is the core idea! Memento's agents learn from experience by storing and retrieving past problem-solving cases, not by changing the fundamental "brain" of the LLM. It's like improving your basketball skills by practicing and remembering plays, not by changing your physical brain structure.
*   **Two-stage Planner–Executor Loop:** Our smart student first makes a plan, then carries it out. Memento agents do the same. This will be explained in detail in [Chapter 2: Planner-Executor Architecture](02_planner_executor_architecture_.md).
*   **Memory-Augmented Learning:** Memento agents don't just "do" things; they *remember* what they did and how it turned out. This memory helps them make better decisions next time.
*   **Comprehensive Tool Ecosystem:** Memento provides a wide range of "tools" that agents can use, just like a human might use a web browser, a calculator, or a code editor.

## How to Get Started with Memento (High-Level)

To see Memento in action, you can interact with its main agent script. This is like telling our "smart student" to start working on problems.

First, you'll need to set up the Memento project. The `README.md` file in the project's main directory provides clear instructions:

```bash
# Clone the Memento project
git clone https://github.com/Agent-on-the-Fly/Memento
cd Memento

# Create a new Python environment (like a dedicated workspace)
conda create -n Memento python=3.11 -y
conda activate Memento

# Navigate to the client directory where the main agent lives
cd Memento/client

# Install necessary libraries
pip install -r requirements.txt
```
This sets up your project environment. You would also set up your API keys for OpenAI and other tools in a `.env` file, as described in the `README.md`.

Once everything is set up, you can run the agent in interactive mode:

```bash
python client/agent.py
```
**What happens here?**
When you run this command, the Memento agent starts up. It will then wait for you to type in a problem or a question. This is your first interaction with the "smart student." You give it a task, and it tries to solve it using its planning, execution, memory, and tools.

## Under the Hood: The Memento Flow (Simplified)

Let's trace a very simple path of how Memento processes a request, using our "smart student" analogy. When you give Memento a problem, it doesn't just blurt out an answer. It goes through a structured thought process.

```mermaid
sequenceDiagram
    Actor->>Memento: "Can you summarize this article?"
    Memento->>Memento: Planner (Thinks: "How to summarize?")
    Note over Memento: Looks at past successful summaries in its memory.
    Memento->>Memento: Executor (Acts: "Read article, then summarize.")
    Memento->>Tool Ecosystem: Use a "Document Processing Tool" to read.
    Tool Ecosystem-->>Memento: Article content delivered.
    Memento-->>Actor: "Here's the summary."
    Memento->>Memento: Learns: "This was a good way to summarize."
```

**Step-by-step Explanation:**

1.  **You give a task:** You, the `Actor`, provide a prompt (e.g., "Summarize this article").
2.  **Memento's Planner thinks:** The `Memento` framework's `Planner` component receives your task. It uses its intelligence (and potentially checks its `Case Memory` for similar past tasks) to decide on a plan. For our "smart student," this is like thinking, "Okay, to summarize an article, I first need to *read* it, then identify main points, and then condense them."
3.  **Memento's Executor acts:** Once the `Planner` has a plan, the `Executor` component takes over. This is where the actual work gets done. If the plan involves using external capabilities (like searching the web or processing a document), the `Executor` will call upon the `Tool Ecosystem`.
4.  **Tools do their job:** In our example, the `Executor` might activate a `Document Processing Tool` (part of the `Tool Ecosystem`) to read the article. The tool performs its specific function and sends the result back to Memento.
5.  **Memento delivers the answer:** After the `Executor` has completed the subtasks using the necessary tools and assembled the final answer, Memento provides it back to you.
6.  **Memento learns:** Crucially, Memento doesn't just forget what it did. It records the successful (or even failed) attempt in its `Case Memory`. This stored experience becomes part of its "lessons learned," which the `Planner` can consult for future tasks. This is how Memento continually improves!

This entire process, from planning to execution to remembering, is orchestrated by the Memento Framework. The main entry point for this is typically handled by the `agent.py` script located in the `client/` directory, which brings together all these components.

## Conclusion

In this chapter, we've introduced the **Memento Framework** as a powerful new way to build AI agents that learn from experience without the need for expensive re-training. We used the analogy of a "smart student" to illustrate how Memento's Planner, Executor, memory-augmented learning, and tool ecosystem work together to solve problems and continuously improve.

You also saw a high-level overview of how to start a Memento agent and the basic flow of how it processes a task.

Next, we'll dive deeper into one of Memento's core concepts: the [Planner-Executor Architecture](02_planner_executor_architecture_.md), and understand how the "smart student" actually plans and executes its tasks step-by-step.


# Chapter 2: Planner-Executor Architecture

Welcome back! In [Chapter 1: Memento Framework](01_memento_framework_.md), we introduced the idea of Memento as a way for AI agents to learn and improve over time, much like a "smart student." We briefly touched upon how this smart student first makes a plan and then carries it out. In this chapter, we'll dive deeper into that exact mechanism: the **Planner-Executor Architecture**.

Imagine our smart student is given a really big, complex assignment – something like "Write a report on the history of AI, including current trends and future predictions." This isn't something they can just answer in one go. They need a strategy. How do they break it down and tackle it effectively?

This is the problem the Planner-Executor Architecture solves. It's Memento's core design for handling complex tasks by splitting them into two distinct, but collaborating, roles: the **Planner** and the **Executor**.

## The Project Manager and the Worker Bee Analogy

Think of it like a small project team:

*   **The Planner is the Project Manager:** Their job is to understand the big goal, break it down into smaller, manageable steps, decide the order of these steps, and delegate them. They don't do the actual work themselves; they just manage it.
*   **The Executor is the Worker Bee:** Their job is to take *one* specific step at a time, use the right tools to get it done, and then report back the result to the Planner. They're focused on completing their immediate task efficiently.

This division of labor makes problem-solving much more organized and robust.

## Key Concepts of Planner-Executor

Let's break down these two roles in Memento:

### 1. The Planner (The Brain)

*   **Role:** The Planner is Memento's "brain" for strategizing. When you give Memento a task, the Planner is the first one to look at it.
*   **Job:** Its main job is to take a complex goal and decompose it into a sequence of simpler, actionable subtasks. It also considers past experiences (from Memento's memory) to figure out the best way to approach the problem.
*   **Output:** A structured plan, often a list of steps or actions in a specific order.

### 2. The Executor (The Hands and Tools)

*   **Role:** The Executor is Memento's "action-taker." It receives one subtask at a time from the Planner.
*   **Job:** Its job is to actually *perform* that subtask. To do this, it has access to a variety of "tools" (like searching the internet, running code, processing documents). It uses the most appropriate tool to complete the current step.
*   **Output:** The result of the subtask, which it then reports back to the Planner.

### Why this architecture is powerful:

| Feature                   | Planner Role                                   | Executor Role                                   | Benefit                                           |
| :------------------------ | :--------------------------------------------- | :---------------------------------------------- | :------------------------------------------------ |
| **Focus**                 | Strategic thinking, task decomposition, sequencing | Tactical execution, tool usage, reporting       | Clear responsibilities, less mental overload.     |
| **Problem Solving**       | Breaks big problems into small ones            | Solves small problems effectively               | Handles complexity gracefully.                    |
| **Error Recovery**        | Can re-plan if an Executor step fails          | Reports detailed results (success/failure)      | Better adaptation and resilience to unexpected issues. |
| **Efficiency**            | Optimizes the overall workflow                 | Efficiently uses specific tools                 | Faster and more accurate task completion.         |

## How Memento Uses Planner-Executor (A Simple Example)

Let's go back to our use case: "Summarize recent news about Company X and its stock performance."

Here's how Memento (using the Planner-Executor) would typically handle it when you run the `agent.py` script:

1.  **You give the task:** You type `Summarize recent news about Company X and its stock performance.` into the Memento agent.
2.  **The Planner springs into action:**
    *   It thinks: "Okay, to summarize news, I first need to *find* the news. Then I need to *read* it, and finally *summarize* it."
    *   It creates a plan like:
        1.  Search for "Company X stock performance news."
        2.  Read the top news articles.
        3.  Synthesize the key information into a summary.
3.  **The Executor takes the first task:** The Planner delegates "Search for 'Company X stock performance news.'" to the Executor.
4.  **The Executor uses a tool:**
    *   The Executor identifies that a "Web Search Tool" is needed.
    *   It calls this tool, passing "Company X stock performance news" as the query.
    *   The Web Search Tool fetches the results and sends them back to the Executor.
5.  **The Executor reports back:** The Executor now has the search results and sends them back to the Planner.
6.  **The Planner continues:**
    *   It sees the search results and now delegates the next task: "Read the top news articles" (using the provided links from the search).
7.  **The Executor uses another tool:**
    *   The Executor might use a "Document Processing Tool" or a "Web Crawler Tool" to read the content of the links.
    *   It gets the content and sends it back to the Planner.
8.  **The Planner decides the final step:** The Planner now has the content of the articles. It might delegate the summarization to the Executor or perform it itself based on its design.
9.  **Final Answer:** Once the summary is ready, the Planner packages it as the "FINAL ANSWER" and presents it to you.

## Under the Hood: The Planner-Executor Flow

Let's visualize this process with a simple task: "Find the latest news on 'quantum computing breakthroughs' and summarize the key findings."

```mermaid
sequenceDiagram
    participant User
    participant Planner
    participant Executor
    participant Tool

    User->>Planner: "Find latest news on 'quantum computing breakthroughs' and summarize."
    Note over Planner: Thinks: "Need to search, then read, then summarize."
    Planner->>Executor: Task 1: "Search for 'quantum computing breakthroughs news'."
    Executor->>Tool: Call "Search Tool" with query.
    Tool-->>Executor: Search results (links and snippets).
    Executor-->>Planner: Result of Task 1: Search links.
    Planner->>Executor: Task 2: "Read articles from provided links."
    Executor->>Tool: Call "Web Crawler Tool" on links.
    Tool-->>Executor: Article content.
    Executor-->>Planner: Result of Task 2: Article content.
    Planner->>Executor: Task 3: "Summarize key findings from content."
    Note over Executor: Uses internal LLM to summarize.
    Executor-->>Planner: Result of Task 3: Summary.
    Planner->>User: FINAL ANSWER: [Summary of breakthroughs]
```

### Diving into the Code (`client/agent.py`)

The orchestration of the Planner and Executor roles happens primarily within the `HierarchicalClient` class in `client/agent.py`.

First, Memento sets up both a `meta_llm` (for the Planner) and an `exec_llm` (for the Executor). These are typically different Large Language Models (LLMs) or different configurations of the same LLM, as specified in the `argparse` arguments (e.g., `gpt-4.1` for planner, `o3` for executor).

```python
# client/agent.py (simplified)
class HierarchicalClient:
    def __init__(self, meta_model: str, exec_model: str):
        # The Planner's LLM
        self.meta_llm = OpenAIBackend(meta_model)
        # The Executor's LLM
        self.exec_llm = OpenAIBackend(exec_model)
        # ... other initialization ...
```
This snippet shows how the `HierarchicalClient` prepares to interact with two different LLMs, one for planning and one for executing.

The main loop for processing a query is in the `process_query` method:

```python
# client/agent.py (simplified process_query method)
async def process_query(self, query: str, file: str, task_id: str = "interactive") -> str:
    # 1. Prepare Planner's initial message
    planner_msgs = [{"role": "system", "content": META_SYSTEM_PROMPT}] + self.shared_history

    for cycle in range(self.MAX_CYCLES): # Memento can re-plan multiple times
        # 2. Planner generates a plan
        meta_reply = await self.meta_llm.chat(planner_msgs)
        meta_content = meta_reply["content"] or ""

        # 3. Check for final answer
        if meta_content.startswith("FINAL ANSWER:"):
            return meta_content[len("FINAL ANSWER:"):].strip()

        # 4. Parse the plan from Planner's output
        tasks = json.loads(_strip_fences(meta_content))["plan"]

        for task in tasks:
            # 5. Executor takes over for each task in the plan
            task_desc = f"Task {task['id']}: {task['description']}"
            exec_msgs = (
                [{"role": "system", "content": EXEC_SYSTEM_PROMPT}] +
                self.shared_history +
                [{"role": "user", "content": task_desc}]
            )
            while True:
                # 6. Executor decides what to do (tool call or direct answer)
                exec_reply = await self.exec_llm.chat(exec_msgs, tools_schema)
                if exec_reply["content"]:
                    # Executor gave a direct text result
                    result_text = str(exec_reply["content"])
                    break
                # 7. If Executor needs a tool, it calls one
                for call in exec_reply.get("tool_calls") or []:
                    t_name = call["function"]["name"]
                    t_args = json.loads(call["function"].get("arguments") or "{}")
                    session = self.sessions[t_name] # Get the session for the tool
                    result_msg = await session.call_tool(t_name, t_args) # Call the tool!
                    result_text = str(result_msg.content)
                    exec_msgs.extend([ # Add tool output to Executor's history
                        {"role": "assistant", "content": None, "tool_calls": [call]},
                        {"role": "tool", "tool_call_id": call["id"], "name": t_name, "content": result_text},
                    ])
            # 8. Executor reports task result back to Planner (via shared_history)
            self.shared_history.append({"role": "assistant", "content": f"Task {task['id']} result: {result_text}"})
        # 9. Loop back to Planner with updated shared_history
        planner_msgs = [{"role": "system", "content": META_SYSTEM_PROMPT}] + self.shared_history
    return meta_content.strip() # Should ideally be a FINAL ANSWER, but could be a partial plan if MAX_CYCLES hit
```

This `process_query` method shows the heart of the Planner-Executor loop:

1.  The `Planner` (using `self.meta_llm`) is prompted with `META_SYSTEM_PROMPT` to generate a `plan`.
2.  If the Planner signals a `FINAL ANSWER`, the process stops.
3.  Otherwise, the Planner's JSON `plan` is parsed into individual `tasks`.
4.  For each `task`, the `Executor` (using `self.exec_llm`) is prompted with `EXEC_SYSTEM_PROMPT` and the current task description.
5.  The Executor either provides a direct content `result_text` or decides to use a **tool** (this is where the `tools_schema` and `session.call_tool` come in).
6.  The result of the Executor's action (either direct text or tool output) is recorded in `self.shared_history`, which is then fed back to the Planner for the next cycle.

This structured conversation between the Planner and Executor, facilitated by a shared history, is how Memento breaks down and solves complex problems.

## Conclusion

The **Planner-Executor Architecture** is fundamental to how Memento operates. By separating the strategic thinking (Planner) from the tactical execution (Executor), Memento agents can tackle complex tasks in a structured, efficient, and adaptable way. This design allows for better problem decomposition, more focused work, and improved error recovery.

Next up, we'll explore the "tools" that the Executor uses to get its job done. These tools are powered by something called **MCP Tooling (FastMCP)**, which we'll cover in [Chapter 3: MCP Tooling (FastMCP)](03_mcp_tooling__fastmcp__.md).


# Chapter 3: MCP Tooling (FastMCP)

Welcome back, future Memento expert! In [Chapter 2: Planner-Executor Architecture](02_planner_executor_architecture_.md), we learned how Memento agents break down big problems into smaller tasks using a Planner and an Executor. The Executor is the "worker bee" that takes action, and crucially, it uses "tools" to get its job done. But how does an AI agent, which is essentially a piece of software, talk to these different tools, which might be other programs, web services, or even local scripts?

Imagine you have a high-tech universal remote control. This remote can control your TV, your sound system, your lights, and even your smart coffee maker, all using different buttons and signals.

This is the problem **MCP Tooling** solves for Memento.

## The Universal Remote for AI Tools

AI agents often need to do many different things: search the web, run code, read documents, analyze images, perform calculations, and more. Each of these capabilities is provided by a separate "tool." Without a standard way to communicate, the Executor would need to learn a different "language" or "interface" for every single tool. This would be incredibly complex and inefficient!

**MCP (Multi-Agent Communication Protocol)** is Memento's universal language and framework. It's the standard way for the Memento Executor to talk to any external tool or service. Think of it as the common "signal" that all your smart gadgets understand, allowing your universal remote (the Executor) to control them.

**`FastMCP`** is a special library that makes it super easy and fast to build these tool servers. It handles all the complex communication details in the background, so you can focus on writing the actual logic for your tool.

So, when the Memento Executor needs to "search the web," it doesn't need to know the specific details of the web search engine. It just sends an MCP message to the "Web Search Tool" using the standard MCP protocol, and `FastMCP` ensures that message gets to the right place and the tool understands what to do.

## Key Concepts of MCP Tooling

Let's break down the essential ideas:

*   **Tool:** A specific capability or service that the agent can use.
    *   **Analogy:** A specific gadget in your house, like your TV or coffee maker.
    *   **Examples in Memento:** A web search engine, a Python interpreter, a document reader, a math calculator.
*   **Tool Server:** A program that "wraps" a tool and exposes its functions through the MCP protocol. It acts as a bridge or a translator.
    *   **Analogy:** The receiver on your TV that understands the universal remote's signal, translates it, and makes the TV change channels.
    *   **Role:** Listens for MCP requests, calls the underlying tool's functions, and sends back the results.
*   **MCP (Multi-Agent Communication Protocol):** The standard "language" or "message format" that tool servers and the Memento client use to talk to each other.
    *   **Analogy:** The specific radio frequency and code words your universal remote uses to talk to all your gadgets.
    *   **Benefit:** Ensures all tools can be accessed in a consistent way.
*   **`FastMCP`:** A Python library specifically designed to simplify building MCP tool servers.
    *   **Analogy:** A special kit that helps you quickly build a receiver for your gadgets that already understands the universal remote's signals. You just plug in your gadget's specific controls.
    *   **Benefit:** Developers can easily define Python functions as "tools" without worrying about the underlying network communication.

## Building a Simple Tool with `FastMCP`: A Math Calculator

Let's see how easy it is to create a tool using `FastMCP`. We'll build a very basic "Math Tool" that can add two numbers.

Imagine the Executor needs to do a simple calculation like `5 + 3`. Instead of doing it itself, it asks our "Math Tool."

Here's how you define such a tool in Memento using `FastMCP` (you can find similar examples in the `Memento/server/` directory, like `server/math_tool.py`):

```python
# server/math_tool.py (simplified)
from mcp.server.fastmcp import FastMCP

# 1. Initialize FastMCP: Tell it we're building a tool server named "math"
mcp = FastMCP("math")

# 2. Define a Python function, and tell FastMCP it's a tool
@mcp.tool()
async def add(a: float, b: float) -> float:
    """Return a + b.""" # This description is important for the agent!
    return a + b

# 3. Run the server: This makes our tool available via MCP
if __name__ == "__main__":
    mcp.run(transport="stdio")
```

**Explanation:**

1.  **`from mcp.server.fastmcp import FastMCP`**: We import the `FastMCP` library.
2.  **`mcp = FastMCP("math")`**: We create an instance of `FastMCP` and give our tool server a unique name: `"math"`. This name is how the Executor will refer to this specific set of tools.
3.  **`@mcp.tool()`**: This is a Python "decorator." It's a special tag that tells `FastMCP`: "Hey, this `add` function right below me is a tool, and you should make it available through the MCP protocol!"
4.  **`async def add(a: float, b: float) -> float:`**: This is just a regular Python asynchronous function. It takes two numbers (`a` and `b`) and returns their sum. `FastMCP` automatically understands the function's name, its input parameters, and its return type. The `docstring` (the text in triple quotes) serves as the tool's description, which is very helpful for the Planner/Executor LLMs.
5.  **`mcp.run(transport="stdio")`**: This line starts the `FastMCP` server. `transport="stdio"` means it will communicate using standard input/output, which is a common way for programs to talk to each other on the same machine.

With these few lines, you've created a fully functional MCP tool server! You don't need to worry about network sockets, JSON parsing, or error handling for the communication layer – `FastMCP` takes care of all that.

## Under the Hood: How the Executor Calls a Tool

Let's trace what happens when the Memento Executor needs to use our `add` tool.

1.  **Planner's Role:** The Planner (from [Chapter 2: Planner-Executor Architecture](02_planner_executor_architecture_.md)) receives a complex query (e.g., "What is 123 plus 456?"). It breaks it down and, as part of its plan, tells the Executor: "Use the 'math' tool's 'add' function with `a=123` and `b=456`."
2.  **Executor's Decision:** The Executor receives this specific subtask. It looks at the available tools (which it learns about through MCP, as we'll see) and understands it needs to call the `add` function from the `math` tool.
3.  **MCP Request:** The Executor (specifically, the `HierarchicalClient` in `client/agent.py`) formulates an MCP request for the `add` tool with the provided arguments.
4.  **`FastMCP` Server Receives:** The `math` tool server, which is running thanks to `FastMCP`, receives this MCP request.
5.  **Function Call:** `FastMCP` extracts the function name (`add`) and arguments (`a=123`, `b=456`) from the request and then calls the actual Python `add` function.
6.  **Tool Executes:** The `add` function performs its calculation and returns `579`.
7.  **MCP Response:** `FastMCP` takes this result, packages it into an MCP response, and sends it back to the Executor.
8.  **Executor Receives Result:** The Executor gets the result (`579`) and reports it back to the Planner (via the `shared_history`), allowing the Planner to continue with the next step of the overall task.

Here's a simplified sequence diagram:

```mermaid
sequenceDiagram
    participant Executor
    participant FastMCP_Server["Math Tool (FastMCP)"]
    participant ToolFunction["add(a, b)"]

    Executor->>FastMCP_Server: "Call 'add' tool function with a=123, b=456"
    FastMCP_Server->>ToolFunction: Call Python function add(123, 456)
    ToolFunction-->>FastMCP_Server: Return result: 579
    FastMCP_Server-->>Executor: Send MCP response with result: 579
    Executor-->>Executor: Processes result for Planner
```

### Diving into the Code (`client/agent.py`)

The `HierarchicalClient` in `client/agent.py` is responsible for orchestrating tool calls.

First, when Memento starts, it connects to all the available tool servers. This is done by iterating through the scripts defined in `args.servers` (like `server/math_tool.py`, `server/code_agent.py`, `server/search_tool.py`, etc.).

```python
# client/agent.py (simplified)
class HierarchicalClient:
    # ...
    async def connect_to_servers(self, scripts: List[str]):
        # Loops through each script path provided (e.g., "../server/math_tool.py")
        for script in scripts:
            # ... setup for stdio communication ...
            session = await self.exit_stack.enter_async_context(ClientSession(stdio, write))
            await session.initialize() # Connects to the server
            # After connecting, it asks the server what tools it offers:
            for tool in (await session.list_tools()).tools:
                self.sessions[tool.name] = session # Stores the tool and its session
        print("Connected tools:", list(self.sessions.keys()))
```
This `connect_to_servers` method is where the `HierarchicalClient` "discovers" all the available tools (like `add` from the `math` server) and how to talk to them. It builds a dictionary `self.sessions` mapping tool names (like "add") to the `ClientSession` object that can communicate with the server hosting that tool.

Then, during the Executor's phase of solving a task, it dynamically calls these tools based on what the LLM decides.

```python
# client/agent.py (simplified process_query method)
# ...
            for task in tasks: # Loop through tasks from the Planner's plan
                # ... prepare Executor's messages ...
                while True:
                    # Executor's LLM decides what to do (tool call or direct answer)
                    exec_reply = await self.exec_llm.chat(exec_msgs, tools_schema)

                    if exec_reply["content"]:
                        # If the Executor provides a direct text answer, we use that
                        result_text = str(exec_reply["content"])
                        break # Exit the while loop for this task

                    # If the Executor decides to use a tool:
                    for call in exec_reply.get("tool_calls") or []:
                        t_name = call["function"]["name"] # e.g., "add"
                        # Parse arguments like {"a": 123, "b": 456}
                        t_args = json.loads(call["function"].get("arguments") or "{}")

                        # Get the session for the specific tool (e.g., "math" session)
                        session = self.sessions[t_name]

                        # --- This is the key line! The actual tool call happens here ---
                        result_msg = await session.call_tool(t_name, t_args)

                        result_text = str(result_msg.content)
                        # Add tool's output to Executor's history for context
                        exec_msgs.extend([
                            {"role": "assistant", "content": None, "tool_calls": [call]},
                            {"role": "tool", "tool_call_id": call["id"], "name": t_name, "content": result_text},
                        ])
# ...
```
In this snippet:
*   `self.exec_llm.chat(exec_msgs, tools_schema)`: The Executor's LLM is given the task and a `tools_schema` (a list of all available tools and their descriptions, generated by `_tools_schema` earlier). The LLM then decides if it needs a tool and, if so, which one and with what arguments.
*   `exec_reply.get("tool_calls")`: If the LLM decides to use a tool, its response will contain `tool_calls`.
*   `session = self.sessions[t_name]`: The `HierarchicalClient` looks up which `ClientSession` (which tool server connection) is associated with the requested tool (e.g., "add" tool).
*   `await session.call_tool(t_name, t_args)`: This is where the Executor actually sends the MCP request to the tool server. `FastMCP` on the server side then handles receiving this, executing the Python function, and sending the response.
*   `result_text = str(result_msg.content)`: The Executor receives the tool's output (like "579") and includes it in its conversation history to inform future decisions.

## Benefits of MCP Tooling with `FastMCP`

| Feature                      | Description                                                                                             | Benefit for Memento Agents                                                                       |
| :--------------------------- | :------------------------------------------------------------------------------------------------------ | :----------------------------------------------------------------------------------------------- |
| **Standardized Interface**   | All tools, regardless of their internal workings, communicate using the same MCP protocol.              | Simplifies integration; the Executor learns one way to talk to *all* tools.                      |
| **Modularity & Flexibility** | Tools are separate, independent services. You can add, remove, or update tools without affecting the core agent. | Easy to extend capabilities, swap out tools (e.g., a different search engine), or build custom ones. |
| **Simplified Development**   | `FastMCP` abstracts away networking, serialization, and other complexities for tool creators.           | Quickly build new tools with minimal boilerplate code, focusing on the tool's core logic.        |
| **Scalability**              | Tool servers can run on the same machine or on different machines, distributed as needed.              | Memento can scale to handle more complex tasks by utilizing many specialized tools.              |
| **Clear Intent**             | Tools' functions have clear names, descriptions, and expected parameters, guiding the LLM.               | Helps the Planner and Executor LLMs accurately choose and use the right tools for a task.         |

## Conclusion

**MCP Tooling (FastMCP)** is the backbone of Memento's ability to interact with the outside world. By providing a standardized communication protocol (MCP) and a simple library for building tool servers (`FastMCP`), Memento agents can seamlessly use a wide array of specialized tools, from web search to code execution. This modular approach makes the agents incredibly powerful, flexible, and easy to extend.

You've now seen how the Executor can leverage these tools to perform actions. Next, we'll look at the **HierarchicalClient**, the central component in `client/agent.py` that ties together the Planner, Executor, and all these wonderful tools into a coherent, problem-solving agent.



# Chapter 4: HierarchicalClient

Welcome back! In [Chapter 3: MCP Tooling (FastMCP)](03_mcp_tooling__fastmcp__.md), we explored how the Executor in Memento agents uses "tools" to perform specific actions. You learned about `FastMCP`, which makes it super easy to create these tools. But who is in charge of telling the Executor *what* tasks to do, and *when* to use these tools? Who manages the overall flow of conversation and ensures the entire plan is executed correctly?

Imagine Memento as a highly skilled project team. We have the **Planner** (the strategist) and the **Executor** (the doer, who uses tools). But for this team to work together seamlessly on a complex project, they need a **Project Leader** or a **Conductor**. Someone who understands the big picture, assigns tasks, tracks progress, and makes sure everyone is on the same page.

This is exactly the role of the **`HierarchicalClient`** in the Memento system.

## The Conductor of the Memento Orchestra

The `HierarchicalClient` is the central Python class that acts as the "brain" or the "conductor" of the entire Memento system. It brings together the [Planner-Executor Architecture](02_planner_executor_architecture_.md) and the [MCP Tooling (FastMCP)](03_mcp_tooling__fastmcp__.md) to solve user questions.

When you ask Memento a question, it's the `HierarchicalClient` that takes charge. It doesn't *do* the planning or executing itself (those are done by LLMs), but it *orchestrates* everything:

*   It gets your question.
*   It talks to the Planner LLM to get a plan.
*   It then talks to the Executor LLM to carry out each step of the plan.
*   It makes sure the Executor can call the right MCP tools.
*   It manages the ongoing conversation, ensuring both the Planner and Executor have all the necessary context from previous steps.
*   It finally delivers the complete answer back to you.

Without the `HierarchicalClient`, the Planner and Executor would be like musicians without a conductor – they might be skilled, but they wouldn't play in harmony to complete a complex piece.

## Key Concepts of `HierarchicalClient`

Let's break down what makes the `HierarchicalClient` so central:

*   **The Brain for Both Planner and Executor:** It holds and manages the connections to the two different Large Language Models (LLMs) that serve as the Planner and the Executor.
    *   **Meta-Planner LLM (`meta_llm`):** This is the high-level strategic thinker. It receives the user's main goal and breaks it down into a sequence of smaller tasks.
    *   **Executor LLM (`exec_llm`):** This is the task-oriented worker. It takes one task from the Planner and figures out how to execute it, often by calling tools.
*   **Shared Conversation History (`shared_history`):** Imagine a shared whiteboard where the Planner and Executor write down what they've done and the results. The `HierarchicalClient` maintains this history, so both LLMs always have the full context of the ongoing problem-solving process.
*   **Tool Manager (`sessions`):** The `HierarchicalClient` discovers and keeps track of all the available [MCP Tooling (FastMCP)](03_mcp_tooling__fastmcp__.md) servers. When the Executor LLM decides to use a tool, the `HierarchicalClient` knows exactly how to connect to that tool and pass along the instructions.
*   **The Planning-Execution Loop:** This is the core cycle that the `HierarchicalClient` drives. It's a continuous back-and-forth between getting a plan, executing its tasks, updating the history, and potentially getting a new plan if the previous one is not finished.

## How the `HierarchicalClient` Works: A Simple Example

Let's use a straightforward question: "What is 123 multiplied by 456?"

When you run `python client/agent.py` and provide this question, here's a high-level view of how the `HierarchicalClient` orchestrates the answer:

1.  **User Input:** You type "What is 123 multiplied by 456?". The `HierarchicalClient` receives this.
2.  **Planner's Turn:** The `HierarchicalClient` sends your question and the current conversation history (empty at first) to the Meta-Planner LLM.
3.  **Planner's Plan:** The Meta-Planner LLM thinks, "To answer this, I need to perform a multiplication." It sends back a plan, likely something like: `[{"id": 1, "description": "Multiply 123 by 456 using a math tool."}]`.
4.  **Executor's Turn (Task 1):** The `HierarchicalClient` takes the first task from the plan and sends it, along with the system prompt for the Executor and the shared history, to the Executor LLM.
5.  **Executor's Action:** The Executor LLM sees the task "Multiply 123 by 456" and knows it has access to a `math.multiply` tool (which it learned about from the `HierarchicalClient`). It then tells the `HierarchicalClient` to call `math.multiply(a=123, b=456)`.
6.  **Tool Execution:** The `HierarchicalClient` receives the tool call request. It looks up the `math` tool in its `sessions` list, connects to the Math Tool Server, and executes the `multiply` function with the given numbers.
7.  **Tool Result:** The Math Tool Server performs `123 * 456 = 56088` and sends this result back to the `HierarchicalClient`.
8.  **Executor Reports:** The `HierarchicalClient` adds this tool result to the conversation history and potentially feeds it back to the Executor LLM for context. The Executor LLM then confirms the task is done, often by simply stating the result: "56088".
9.  **Shared History Update:** The `HierarchicalClient` adds "Task 1 result: 56088" to the `shared_history`.
10. **Planner's Turn (Re-evaluate):** The `HierarchicalClient` goes back to the Meta-Planner LLM, providing the updated `shared_history`. The Planner sees the task is complete and recognizes it has the final answer.
11. **Final Answer:** The Meta-Planner LLM responds with "FINAL ANSWER: 56088". The `HierarchicalClient` receives this and passes it back to you.

## Under the Hood: The `HierarchicalClient` Flow

Let's visualize the flow for our simple math problem:

```mermaid
sequenceDiagram
    participant User
    participant HierarchicalClient
    participant MetaPlannerLLM["Meta-Planner LLM"]
    participant ExecutorLLM["Executor LLM"]
    participant MathToolServer["Math Tool Server"]

    User->>HierarchicalClient: "What is 123 multiplied by 456?"
    HierarchicalClient->>MetaPlannerLLM: Question + System Prompt
    Note over MetaPlannerLLM: Thinks: "Need to multiply numbers."
    MetaPlannerLLM-->>HierarchicalClient: Plan: [{"id": 1, "description": "Multiply 123 and 456"}]
    HierarchicalClient->>ExecutorLLM: Task 1: "Multiply 123 and 456" + System Prompt
    Note over ExecutorLLM: Thinks: "Call math.multiply(123, 456)."
    ExecutorLLM-->>HierarchicalClient: Tool call: math.multiply(a=123, b=456)
    HierarchicalClient->>MathToolServer: Execute math.multiply(123, 456)
    MathToolServer-->>HierarchicalClient: Tool result: 56088
    HierarchicalClient->>ExecutorLLM: Tool result 56088 (for context)
    ExecutorLLM-->>HierarchicalClient: Task 1 result: 56088
    HierarchicalClient->>MetaPlannerLLM: Updated History + System Prompt
    Note over MetaPlannerLLM: Sees task 1 complete and result.
    MetaPlannerLLM-->>HierarchicalClient: FINAL ANSWER: 56088
    HierarchicalClient-->>User: FINAL ANSWER: 56088
```

### Diving into the Code (`client/agent.py`)

The `HierarchicalClient` class in `client/agent.py` is where all this orchestration happens. Let's look at some key parts:

#### 1. Initializing the Conductor

When the `HierarchicalClient` is created, it sets up its "brains" (the LLM backends for Planner and Executor) and its main memory components.

```python
# client/agent.py (simplified __init__ method)
class HierarchicalClient:
    MAX_CYCLES = 3 # Max times Planner can re-plan

    def __init__(self, meta_model: str, exec_model: str):
        # 1. Setup the Planner's LLM (the Meta-Planner)
        self.meta_llm = OpenAIBackend(meta_model)
        # 2. Setup the Executor's LLM
        self.exec_llm = OpenAIBackend(exec_model)
        # 3. Storage for connected tool sessions (key: tool name, value: session)
        self.sessions: Dict[str, ClientSession] = {}
        # 4. The shared conversation history between Planner and Executor
        self.shared_history: List[Dict[str, str]] = []
```
Here, `meta_llm` and `exec_llm` are instances of `OpenAIBackend` (which we'll cover in [Chapter 6: OpenAI Chat Backend](06_openai_chat_backend_.md)). `self.sessions` will store all the connections to various [MCP Tooling (FastMCP)](03_mcp_tooling__fastmcp__.md) servers, and `self.shared_history` is crucial for maintaining context.

#### 2. Connecting to Tools

Before it can even start solving problems, the `HierarchicalClient` needs to "discover" and connect to all available tools. This happens in the `connect_to_servers` method.

```python
# client/agent.py (simplified connect_to_servers method)
async def connect_to_servers(self, scripts: List[str]):
    from contextlib import AsyncExitStack
    self.exit_stack = AsyncExitStack()
    for script in scripts: # Loop through each tool server script path
        # ... (code to launch the script as a process) ...
        # Establish a communication session with the tool server
        session = await self.exit_stack.enter_async_context(ClientSession(stdio, write))
        await session.initialize() # Initialize the MCP connection
        for tool in (await session.list_tools()).tools:
            # Store the session for each tool it offers
            self.sessions[tool.name] = session
    logger.info("Connected tools: %s", list(self.sessions.keys()))
```
This method essentially goes through a list of tool server scripts (like `math_tool.py`, `code_agent.py`), starts them up, and then uses `ClientSession` to establish an MCP communication channel. It then asks each server what tools it provides (e.g., `math.add`, `code.execute`) and stores these tool names along with their communication session in `self.sessions`.

#### 3. Orchestrating the Problem-Solving Loop (`process_query`)

This is the heart of the `HierarchicalClient`. The `process_query` method manages the entire Planner-Executor dance.

```python
# client/agent.py (simplified process_query method - Planner's turn)
async def process_query(self, query: str, file: str, task_id: str = "interactive") -> str:
    # Get schema for all available tools (for Executor LLM)
    tools_schema = await self._tools_schema()
    # Initialize shared history with the user's initial query
    self.shared_history = [{"role": "user", "content": f"{query}\ntask_id: {task_id}\nfile_path: {file}\n"}]

    # Prepare messages for the Planner LLM, including its system prompt
    planner_msgs = [{"role": "system", "content": META_SYSTEM_PROMPT}] + self.shared_history

    for cycle in range(self.MAX_CYCLES): # Allow the Planner to re-plan multiple times
        # 1. Ask the Planner LLM for a plan
        meta_reply = await self.meta_llm.chat(planner_msgs)
        meta_content = meta_reply["content"] or ""
        self.shared_history.append({"role": "assistant", "content": meta_content}) # Record Planner's response

        # 2. Check if the Planner has given a FINAL ANSWER
        if meta_content.startswith("FINAL ANSWER:"):
            return meta_content[len("FINAL ANSWER:"):].strip()

        # 3. If not, parse the plan into individual tasks
        tasks = json.loads(_strip_fences(meta_content))["plan"]

        # ... (Executor's turn loop will follow here for each task) ...

        # After all tasks in the current plan are done, prepare for the next Planner cycle
        planner_msgs = [{"role": "system", "content": META_SYSTEM_PROMPT}] + self.shared_history
    return meta_content.strip() # If max cycles reached without FINAL ANSWER
```
This snippet shows how the `HierarchicalClient` first sets up the `shared_history`, then enters a loop. In each loop, it:
1.  Prompts the `meta_llm` (Planner) with the `META_SYSTEM_PROMPT` and the current `shared_history`.
2.  Appends the Planner's reply to `shared_history`.
3.  Checks if the Planner provided a `FINAL ANSWER`. If so, it's done.
4.  Otherwise, it parses the Planner's JSON output to get a list of `tasks`.

Now, for each task in that plan, the `HierarchicalClient` passes control to the Executor:

```python
# client/agent.py (simplified process_query method - Executor's turn)
# ... (inside the 'for task in tasks:' loop) ...
            for task in tasks: # For each task in the Planner's current plan
                task_desc = f"Task {task['id']}: {task['description']}"
                # Prepare messages for the Executor LLM, including its system prompt
                exec_msgs = (
                    [{"role": "system", "content": EXEC_SYSTEM_PROMPT}] +
                    self.shared_history + # Provide full context
                    [{"role": "user", "content": task_desc}] # The specific task
                )
                while True: # Executor might take multiple steps (tool calls) for one task
                    # 1. Ask the Executor LLM what to do
                    exec_reply = await self.exec_llm.chat(exec_msgs, tools_schema) # tools_schema tells LLM about available tools
                    if exec_reply["content"]: # Executor provided a direct text answer
                        result_text = str(exec_reply["content"])
                        break # Task completed by direct answer
                    # 2. If Executor needs a tool, process the tool call
                    for call in exec_reply.get("tool_calls") or []:
                        t_name = call["function"]["name"] # Tool name (e.g., "add")
                        t_args = json.loads(call["function"].get("arguments") or "{}") # Tool arguments
                        session = self.sessions[t_name] # Find the right tool connection
                        result_msg = await session.call_tool(t_name, t_args) # Execute the tool!
                        result_text = str(result_msg.content)
                        exec_msgs.extend([ # Add tool call and result to Executor's history
                            {"role": "assistant", "content": None, "tool_calls": [call]},
                            {"role": "tool", "tool_call_id": call["id"], "name": t_name, "content": result_text},
                        ])
                # 3. After Executor completes the task, update shared history for the Planner
                self.shared_history.append({"role": "assistant", "content": f"Task {task['id']} result: {result_text}"})
# ...
```
This section within `process_query` shows the Executor's role:
1.  It prepares messages for the `exec_llm` (Executor) with its `EXEC_SYSTEM_PROMPT`, the `shared_history`, and the current task description.
2.  It calls the `exec_llm`. The Executor LLM can either directly provide a result or suggest a `tool_call`.
3.  If a `tool_call` is suggested, the `HierarchicalClient` finds the correct tool session from `self.sessions` and executes the tool using `session.call_tool`.
4.  The result from the tool (or the Executor's direct answer) is then added to the `shared_history`.
This process repeats for each task in the plan. Once all tasks are executed, the loop returns to the Planner to re-evaluate the overall progress.

## Benefits of `HierarchicalClient`

| Feature                        | Description                                                                    | Benefit for Memento Agents                                                |
| :----------------------------- | :----------------------------------------------------------------------------- | :------------------------------------------------------------------------ |
| **Central Orchestration**      | Manages the entire flow from user query to final answer.                       | Single point of control, ensuring smooth operation.                       |
| **Conversation Management**    | Maintains `shared_history` for continuous context.                             | Enables complex, multi-step problem solving; LLMs don't lose track.       |
| **Seamless Tool Integration**  | Connects to and calls various [MCP Tooling (FastMCP)](03_mcp_tooling__fastmcp__.md) servers. | Expands agent capabilities to interact with the real world.               |
| **Hierarchical Control**       | Separates high-level planning (Meta-Planner) from tactical execution (Executor). | Improves efficiency, robustness, and problem-solving for complex tasks.   |
| **Flexibility & Modularity**   | Planner and Executor LLMs can be different models; tools are plug-and-play.    | Allows easy upgrades, customization, and specialization of components.    |

## Conclusion

The **`HierarchicalClient`** is the unsung hero of the Memento framework, acting as the intelligent conductor that brings all the powerful components—the Planner LLM, the Executor LLM, and the diverse MCP tools—into a harmonious system. It manages the conversation, orchestrates the execution of tasks, and ensures that Memento agents can tackle complex problems by systematically planning, acting, and learning.

Now that you understand how the `HierarchicalClient` uses tool servers, in the next chapter, we'll take a deeper look at the general principles behind **[MCP Tool Server (Generic)](05_mcp_tool_server__generic__.md)**. This will give you an even clearer picture of how Memento's tools are designed to communicate and function within the broader system.


# Chapter 5: MCP Tool Server (Generic)

Welcome back, Memento explorer! In [Chapter 4: HierarchicalClient](04_hierarchicalclient_.md), we learned how the `HierarchicalClient` acts as the grand conductor, orchestrating the Planner, the Executor, and all the various "tools" that help Memento solve complex problems. But where do these tools actually *live*? How are they structured, and what makes them so powerful yet easy for Memento to use?

Imagine a general contractor building a house (that's our `HierarchicalClient`). They are responsible for the overall project, but they don't do all the specialized work themselves. Instead, they call upon skilled tradespeople: a plumber for the pipes, an electrician for the wiring, a carpenter for the framing, and so on. Each tradesperson is an expert in their specific field.

In the Memento world, these specialized tradespeople are what we call **MCP Tool Servers**.

## The Specialized Tradesperson for Memento Agents

An **MCP Tool Server** is essentially a standalone program that specializes in one particular domain. It "owns" a set of related capabilities (its "tools") and makes them available to the `Memento` agent (specifically, the Executor through the `HierarchicalClient`) using the [MCP (Multi-Agent Communication Protocol)](03_mcp_tooling__fastmcp__.md).

**What problem does this solve?**
If Memento agents had to handle everything themselves – like running code, searching the web, processing documents, doing math, or analyzing images – they would become incredibly large, complex, and hard to maintain. By creating separate, specialized tool servers, Memento gains:

*   **Modularity**: Each server focuses on one job, making it easier to develop, test, and update.
*   **Scalability**: Different tools can run on different machines if needed, or be managed independently.
*   **Security**: Capabilities like code execution can be isolated in a controlled environment within their own server.

For example, when the `HierarchicalClient` needs to run some Python code, it doesn't try to run it directly. Instead, it sends a request to the dedicated "Code Execution Tool Server." This server then handles the code execution securely and efficiently, sending back the results.

Let's look at how these specialized servers are built and used.

## Key Concepts of an MCP Tool Server

Here are the core ideas behind a generic MCP Tool Server:

*   **Standalone Program**: An MCP Tool Server is a separate Python script (or other program) that runs independently. It acts as a service.
    *   **Analogy**: A local plumber's shop or an electrician's workshop.
*   **Specialized Domain**: Each server is designed for a single type of task, like "math calculations," "web browsing," or "file management."
    *   **Analogy**: The plumber only does plumbing; the electrician only does electrical work.
*   **Tools (Capabilities)**: Inside each server, there are one or more specific functions (tools) that perform actions related to its domain.
    *   **Analogy**: The plumber knows how to "fix a leaky faucet" or "install a new water heater."
*   **`FastMCP` Protocol**: Tool servers use the `FastMCP` library to expose their tools via the [MCP (Multi-Agent Communication Protocol)](03_mcp_tooling__fastmcp__.md). `FastMCP` handles all the communication, so developers can focus on the tool's logic.
    *   **Analogy**: A standardized request form that the general contractor uses to tell any tradesperson what job needs to be done, and how the tradesperson reports back.

## Building a Simple MCP Tool Server: A "Code Execution" Example

Let's imagine the `HierarchicalClient` needs to run a command in a terminal, like `ls -la` to list files. It will ask the "Code Execution Tool Server" to do this.

Here’s a simplified version of what a `Code Tool Server` (like `server/code_agent.py`) might look like using `FastMCP`:

```python
# server/code_agent.py (simplified)
import os
from mcp.server.fastmcp import FastMCP

# 1. Initialize FastMCP: Give our server a name
mcp = FastMCP("code_exec")

# Helper function (details are complex, but the agent just needs to call it)
def _run_command_in_sandbox(command: str, workspace_path: str) -> str:
    # In a real server, this would securely execute the command
    # in a dedicated workspace and capture its output.
    # For simplicity, we'll just simulate it.
    if "ls -la" in command:
        return "File1.txt\nFile2.py\n"
    return f"Simulated execution of: {command}"

# 2. Define a Python function as a tool
@mcp.tool()
async def execute_terminal_command(
    command: str,
    task_cache_dir: str # Auto-injected by Memento for task-specific workspace
) -> str:
    """
    Execute a terminal command within a task-specific workspace.

    Args:
        command (str): The shell command to execute (e.g., 'ls -la').
        task_cache_dir (str): The path to the task's cache directory (auto-injected).

    Returns:
        str: The output (stdout/stderr) of the executed command.
    """
    # Use the provided task_cache_dir to determine the actual workspace path
    workspace_path = os.path.join(task_cache_dir, "workspace")
    # Call the actual logic to run the command
    result = _run_command_in_sandbox(command, workspace_path)
    return f"Command result for workspace '{workspace_path}':\n{result}"

# 3. Run the server
if __name__ == "__main__":
    mcp.run(transport="stdio")
```

**Explanation of the Code:**

1.  **`mcp = FastMCP("code_exec")`**: We create a `FastMCP` instance, naming this server `"code_exec"`. This name is crucial because it's how the `HierarchicalClient` will know which server to send its requests to.
2.  **`@mcp.tool()`**: This special decorator (a Python "tag") tells `FastMCP` that the function right below it (`execute_terminal_command`) is a tool that should be exposed through MCP.
3.  **`async def execute_terminal_command(...)`**: This is our actual tool function. It takes a `command` string and a `task_cache_dir` (which Memento automatically injects to manage task-specific files). The docstring inside the function (the text in triple quotes) is very important! It tells the LLMs (Planner and Executor) what the tool does, what arguments it needs, and what it returns.
4.  **`_run_command_in_sandbox(...)`**: This represents the actual, more complex logic that would safely execute the command in a secure, isolated environment. We've simplified it here to focus on the server's role.
5.  **`mcp.run(transport="stdio")`**: This line starts the `FastMCP` server, making the `execute_terminal_command` tool available. `transport="stdio"` means it communicates via standard input/output, which is common when Memento runs these servers as child processes.

This simple structure allows you to wrap any Python function as a tool accessible to Memento agents.

## Under the Hood: How a Tool Server Processes a Request

Let's trace what happens when the Memento `HierarchicalClient` asks our `Code Tool Server` to "list all files."

1.  **Planner's Plan**: The `HierarchicalClient`'s Planner determines that a complex task (e.g., "Analyze files in the current directory") requires listing files first. It includes a step in its plan like: "Use the `code_exec` tool's `execute_terminal_command` with `command='ls -la'`."
2.  **Executor's Action**: The `HierarchicalClient` then passes this specific task to its Executor. The Executor recognizes the need for a tool call.
3.  **`HierarchicalClient` Connects**: The `HierarchicalClient` knows (from its `self.sessions` mapping, as discussed in [Chapter 4: HierarchicalClient](04_hierarchicalclient_.md)) how to talk to the `"code_exec"` server.
4.  **MCP Request Sent**: The `HierarchicalClient` sends an MCP message to the `code_exec` server, requesting to call `execute_terminal_command` with the argument `command='ls -la'` (and the `task_cache_dir`).
5.  **`FastMCP` Receives**: The `FastMCP` server for `"code_exec"` receives this message. It automatically decodes the request, identifies the `execute_terminal_command` function, and extracts the arguments.
6.  **Tool Function Executed**: `FastMCP` then calls the actual `execute_terminal_command` Python function within its server process.
7.  **Tool's Logic Runs**: Inside the `execute_terminal_command` function, our simplified `_run_command_in_sandbox` is called, simulating the execution of `ls -la`.
8.  **Result Returned**: The `execute_terminal_command` function returns its output (e.g., "Command result for workspace...").
9.  **MCP Response Sent**: `FastMCP` takes this result, packages it into an MCP response, and sends it back to the `HierarchicalClient`.
10. **`HierarchicalClient` Processes**: The `HierarchicalClient` receives the tool's output and updates its `shared_history`, making the result available for the Planner's next reasoning step.

Here's a simplified sequence diagram:

```mermaid
sequenceDiagram
    participant HierarchicalClient
    participant CodeToolServer["MCP Code Tool Server (FastMCP)"]
    participant execute_terminal_command["Tool: execute_terminal_command()"]

    HierarchicalClient->>CodeToolServer: "Call execute_terminal_command(command='ls -la', ...)"
    Note over CodeToolServer: FastMCP decodes request
    CodeToolServer->>execute_terminal_command: Call Python function execute_terminal_command()
    execute_terminal_command-->>CodeToolServer: Return result: "File1.txt\nFile2.py\n..."
    Note over CodeToolServer: FastMCP encodes response
    CodeToolServer-->>HierarchicalClient: Send MCP response with result
    HierarchicalClient-->>HierarchicalClient: Processes result for Planner/Executor
```

### Diving into the Code (`server/code_agent.py`)

The file `server/code_agent.py` is a prime example of a robust MCP Tool Server. It hosts several tools related to code execution and workspace management.

First, the initialization:

```python
# server/code_agent.py (snippet)
from mcp.server.fastmcp import FastMCP
# ... other imports for actual functionality ...

# FastMCP server instance
mcp = FastMCP("code_exec")
```
This sets up the `FastMCP` instance, naming this particular server `"code_exec"`. All tools defined within this script will be associated with this server.

Next, let's look at one of its core tools, `execute_terminal_command`:

```python
# server/code_agent.py (snippet of execute_terminal_command tool)
@mcp.tool()
async def execute_terminal_command(
    command: str,
    task_cache_dir: str | None = None, # Memento injects this
    verbose: bool = False,
) -> str:
    """
    Execute terminal command in workspace directory context.
    ... (Detailed docstring for LLM) ...
    """
    if not command:
        return "❌ Error: Command cannot be empty."

    # This helper gets or creates the actual directory for the task
    workspace_dir = _get_workspace_dir(task_cache_dir)

    # Get or create a sandbox environment for this workspace
    sandbox_instance = _get_or_create_sandbox(workspace_dir, "subprocess", verbose, False)

    # Execute the command using the sandbox
    result = sandbox_instance.execute_terminal_command(command)

    return result
```
Here, you can see the `@mcp.tool()` decorator in action. The `task_cache_dir` argument is critical for Memento, as it ensures that each task gets its own isolated workspace, preventing conflicts and improving security. The `_get_workspace_dir` and `_get_or_create_sandbox` functions handle the setup of this isolated environment, and `sandbox_instance.execute_terminal_command` performs the actual work.

Other tool servers like `server/search_tool.py`, `server/math_tool.py`, `server/documents_tool.py`, `server/video_tool.py`, `server/ai_crawl.py`, `server/serp_search.py`, `server/crawl_page.py`, and `server/excel_tool.py` follow the exact same pattern:
1.  Initialize `FastMCP` with a unique server name.
2.  Define Python `async` functions.
3.  Decorate them with `@mcp.tool()`.
4.  Provide clear docstrings.
5.  Call `mcp.run()` at the end.

## Benefits of MCP Tool Servers (Generic)

| Feature                    | Description                                                                                             | Benefit for Memento Agents                                                                |
| :------------------------- | :------------------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------- |
| **Specialization**         | Each server focuses on a single domain (e.g., code, search, math).                                      | Highly efficient and expert tools; easier for LLMs to choose the right one.               |
| **Modularity**             | Servers are independent programs, decoupled from the core Memento agent.                                | Easy to add, update, or replace tools without affecting the whole system.                 |
| **Isolation & Security**   | Actions like code execution or file access happen in a separate, controlled environment.                | Enhances security and stability, preventing unintended side effects on the main agent.    |
| **Simplified Development** | `FastMCP` abstracts away communication complexities, letting developers focus on tool logic.            | New tools can be created quickly and easily with minimal boilerplate code.                |
| **Scalability**            | Tool servers can be deployed and run flexibly (locally, on different machines, or in containers).       | Memento can grow to handle more complex and resource-intensive tasks.                     |
| **Clear LLM Guidance**     | Detailed docstrings for each tool function provide clear guidance for the Planner and Executor LLMs.    | LLMs can understand exactly what a tool does and how to use it effectively.               |

## Conclusion

**MCP Tool Servers (Generic)** are the specialized, external workforces that empower Memento agents. By encapsulating specific capabilities within dedicated, `FastMCP`-powered programs, Memento achieves unparalleled modularity, security, and flexibility. This design allows the `HierarchicalClient` to act as a smart general contractor, dispatching tasks to the right expert tool server and seamlessly integrating their specialized outputs into its problem-solving flow.


 Chapter 6: OpenAI Chat Backend

Welcome back! In [Chapter 5: MCP Tool Server (Generic)](05_mcp_tool_server__generic__.md), we explored how Memento's Executor uses specialized tool servers (like a Math Tool or Code Execution Tool) to perform specific actions. These tools are Memento's "hands and feet" in the world, allowing it to interact and gather information.

But how do Memento agents—specifically the Planner and Executor LLMs—actually *think* and *decide* what to do? How do they communicate with the powerful Large Language Models (LLMs) like those offered by OpenAI to generate plans, interpret results, or formulate answers?

Imagine Memento as a team with a highly intelligent, multilingual human translator who is responsible for all communication with a super-smart "brain" in another country. This translator takes the team's questions, translates them perfectly into the brain's language, sends them, waits for a response, and then translates the brain's complex answers back for the team. This translator is also very reliable, making sure the message always gets through, even if there's a temporary hiccup in the connection.

This "reliable translator and messenger" for Memento is the **OpenAI Chat Backend**.

## The Reliable Messenger to the LLM Brain

The **OpenAI Chat Backend** is the component that handles all direct communication between the Memento agent and OpenAI's (or compatible) Large Language Models. Whenever the Planner needs to generate a plan, or the Executor needs to decide on an action or summarize a tool's output, it relies on this backend to talk to the LLM.

**What problem does this solve?**
Interacting with LLMs involves specific message formats, API calls, and often requires handling network issues. The OpenAI Chat Backend abstracts all this complexity away. It ensures that Memento can reliably:
1.  **Send conversations:** Take a list of messages (including system instructions, user queries, and past turns) and send them to the LLM.
2.  **Receive responses:** Get the LLM's generated text or tool calls back.
3.  **Handle errors:** Automatically retry failed requests, making communication robust.

It’s like Memento sends a letter, and the OpenAI Chat Backend makes sure it reaches the LLM, gets a reply, and even re-sends it if the mail carrier temporarily loses it.

## Key Concepts of OpenAI Chat Backend

Let's break down the essential ideas behind this critical component:

*   **The LLM Connection**: This backend is the direct link to the actual Large Language Model (e.g., GPT-4, GPT-3.5) hosted by OpenAI or a compatible provider. It's how Memento "talks" to the AI brain.
*   **Message Formatting**: LLMs expect conversations in a specific format (a list of "messages" with "role" like system, user, assistant). The backend takes care of packaging Memento's conversation history into this format.
*   **Tool Calling**: When an LLM decides it needs to use one of Memento's [MCP Tool Server (Generic)](05_mcp_tool_server__generic__.md) tools (e.g., `math.add`), the backend helps interpret this "tool call" from the LLM's response.
*   **Retry Logic**: The internet isn't always perfect! API calls can sometimes fail temporarily. The backend includes "retry logic" to automatically try again a few times if a request doesn't go through, ensuring Memento's operations are reliable.
*   **API Key and Base URL**: To talk to OpenAI, you need an `OPENAI_API_KEY` (like a secret password) and sometimes a `OPENAI_BASE_URL` (the address of the LLM service). The backend uses these to authenticate and connect.

## How Memento Uses the OpenAI Chat Backend

You, as a user, don't directly interact with the `OpenAIBackend`. Instead, it's used internally by the `HierarchicalClient`.

Recall from [Chapter 4: HierarchicalClient](04_hierarchicalclient_.md) that the `HierarchicalClient` has two main LLM "brains": `meta_llm` (for the Planner) and `exec_llm` (for the Executor). Both of these are instances of the `OpenAIBackend`.

Let's consider our example from previous chapters: "What is 123 multiplied by 456?".

1.  **Planner Needs to Think**: The `HierarchicalClient` receives your question. It needs the Planner LLM to come up with a plan.
2.  **`HierarchicalClient` Asks `meta_llm`**: The `HierarchicalClient` prepares the user's question and system instructions as a list of "messages." It then hands these messages to its `meta_llm` (which is an `OpenAIBackend` instance).
3.  **`OpenAIBackend` Sends to OpenAI**: The `meta_llm` (our `OpenAIBackend`) takes these messages, adds your API key, and sends them over the internet to the OpenAI API.
4.  **OpenAI Processes and Replies**: The OpenAI LLM processes the request and generates a plan (e.g., "Use a math tool to multiply 123 by 456"). It sends this plan back to the `OpenAIBackend`.
5.  **`OpenAIBackend` Returns to `HierarchicalClient`**: The `OpenAIBackend` receives the plan, parses it, and gives it back to the `HierarchicalClient`.
6.  **Executor Needs to Act**: The `HierarchicalClient` now has a plan. It takes the first task from the plan and gives it to its `exec_llm` (another `OpenAIBackend` instance) for execution.
7.  **`OpenAIBackend` Sends Executor's Task**: The `exec_llm` sends the task description to the OpenAI API.
8.  **OpenAI Suggests Tool Call**: The OpenAI LLM, acting as the Executor, realizes it needs the `math.multiply` tool. It generates a "tool call" response.
9.  **`OpenAIBackend` Parses Tool Call**: The `OpenAIBackend` receives this tool call and extracts the tool name (`math.multiply`) and arguments (`a=123, b=456`). It returns this information to the `HierarchicalClient`.
10. **`HierarchicalClient` Executes Tool**: The `HierarchicalClient` then uses its [MCP Tooling (FastMCP)](03_mcp_tooling__fastmcp__.md) to actually call the `math.multiply` tool.
11. **Executor Needs to Conclude**: After the tool runs, the `HierarchicalClient` feeds the tool's result back to the `exec_llm` (the `OpenAIBackend` instance).
12. **`OpenAIBackend` Gets Final Executor Output**: The `exec_llm` (OpenAI Backend) sends the tool result to the OpenAI API, which then provides a concise summary of the task's completion, and the `OpenAIBackend` relays it back to the `HierarchicalClient`.

This cycle repeats until the final answer is ready. The `OpenAIBackend` is the invisible workhorse making all LLM interactions possible.

## Under the Hood: The OpenAI Chat Backend Flow

Let's visualize a simple interaction for a Planner LLM getting a plan:

```mermaid
sequenceDiagram
    participant HierarchicalClient
    participant OpenAIBackend["OpenAI Chat Backend"]
    participant OpenAIAPI["OpenAI API"]

    HierarchicalClient->>OpenAIBackend: Call chat() with Planner messages
    Note over OpenAIBackend: Adds API key, handles retries if needed.
    OpenAIBackend->>OpenAIAPI: Send API request (messages)
    OpenAIAPI-->>OpenAIBackend: Receive API response (plan)
    Note over OpenAIBackend: Extracts content or tool calls from response.
    OpenAIBackend-->>HierarchicalClient: Return processed plan
    HierarchicalClient-->>HierarchicalClient: Uses plan to orchestrate next steps
```

### Diving into the Code (`client/agent.py`)

The `OpenAIBackend` class is defined in `client/agent.py`.

#### 1. Initializing the Backend

The `HierarchicalClient` creates instances of `OpenAIBackend` for its Planner and Executor roles.

```python
# client/agent.py (simplified HierarchicalClient.__init__ method)
class HierarchicalClient:
    def __init__(self, meta_model: str, exec_model: str):
        # meta_llm is for the Planner
        self.meta_llm = OpenAIBackend(meta_model)
        # exec_llm is for the Executor
        self.exec_llm = OpenAIBackend(exec_model)
        # ... other initialization ...
```
This shows that `self.meta_llm` and `self.exec_llm` are both instances of `OpenAIBackend`. They take a `model` name (like "gpt-4.1") as an argument, allowing different models to be used for different roles.

Now let's look at the `OpenAIBackend` class itself:

```python
# client/agent.py (simplified OpenAIBackend.__init__ method)
class OpenAIBackend(ChatBackend): # Inherits from a base ChatBackend class
    def __init__(self, model: str):
        self.model = model
        self.client = AsyncOpenAI(
            api_key=os.getenv("OPENAI_API_KEY"), # Get API key from environment
            base_url=os.getenv("OPENAI_BASE_URL"), # Get base URL from environment
        )
```
In its `__init__` method:
*   `self.model` stores the name of the LLM model to use (e.g., "gpt-4.1").
*   `self.client = AsyncOpenAI(...)` creates an asynchronous client object from the `openai` library. This client handles the actual HTTP requests to the OpenAI API. It gets the API key and base URL from environment variables, which is important for security and flexibility.

#### 2. Sending Messages and Handling Responses (`chat` method)

The core logic for communicating with the LLM is in the `chat` method.

```python
# client/agent.py (simplified OpenAIBackend.chat method)
class OpenAIBackend(ChatBackend):
    # ... __init__ method ...

    @retry( # This decorator enables the retry logic!
        stop=stop_after_attempt(3), # Try up to 3 times
        wait=wait_exponential(multiplier=1, min=2, max=10), # Wait longer between retries
        reraise=True, # Re-raise error if all retries fail
        before_sleep=before_sleep_log(logger, logging.WARNING),
    )
    async def chat(
        self,
        messages: List[Dict[str, Any]], # The conversation history
        tools: List[Dict[str, Any]] | None = None, # Available tools schema
        tool_choice: str | None = "auto",
        max_tokens: int = 15000,
    ) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
        }
        if tools: # If tools are provided, add them to the payload
            payload["tools"] = tools
            payload["tool_choice"] = tool_choice

        # This line sends the actual request to the OpenAI API!
        resp = await self.client.chat.completions.create(**payload)

        msg = resp.choices[0].message
        tool_calls = None
        if getattr(msg, "tool_calls", None):
            # If the LLM's response includes tool calls, extract them
            tool_calls = [
                {
                    "id": tc.id,
                    "type": tc.type,
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in getattr(msg, "tool_calls")
            ]
        # Return the content and any tool calls
        return {"content": msg.content, "tool_calls": tool_calls}
```
Let's break this down:
*   **`@retry(...)`**: This is a powerful feature! If the `await self.client.chat.completions.create(**payload)` line fails (e.g., due to a temporary network issue), this decorator automatically retries the call up to 3 times, waiting a bit longer each time. This makes the system much more robust.
*   **`messages`**: This list contains the entire conversation history (system instructions, user prompts, previous assistant replies, tool outputs), formatted for the LLM.
*   **`tools`**: If the LLM is acting as the Executor and has access to tools (like `math.add`), their definitions are passed here. This allows the LLM to "know" which tools it can use.
*   **`payload`**: This dictionary is constructed with all the necessary information (`model`, `messages`, `max_tokens`, `tools`) that will be sent to the OpenAI API.
*   **`await self.client.chat.completions.create(**payload)`**: This is the core line! It asynchronously sends the request to the OpenAI API and waits for the response.
*   **Processing `resp`**: Once the response `resp` is received, the code extracts the actual text content (`msg.content`) or any `tool_calls` that the LLM might have decided to make.
*   **Return Value**: The method returns a dictionary containing the LLM's text content and a list of any tool calls.

This `chat` method is called repeatedly by the `HierarchicalClient` for both `meta_llm` and `exec_llm` whenever an LLM interaction is required.

## Benefits of the OpenAI Chat Backend

| Feature                     | Description                                                                    | Benefit for Memento Agents                                                |
| :-------------------------- | :----------------------------------------------------------------------------- | :------------------------------------------------------------------------ |
| **LLM Abstraction**         | Handles all low-level API communication details with OpenAI.                   | Simplifies agent development; Memento doesn't need to know API specifics. |
| **Reliable Communication**  | Includes built-in retry logic for API calls.                                   | Ensures agent tasks are not derailed by temporary network issues.         |
| **Flexible Model Choice**   | Allows specifying different LLM models for Planner and Executor.               | Enables using specialized or cost-effective models for different roles.   |
| **Tool Call Handling**      | Parses LLM responses for structured tool call requests.                        | Essential for the Executor to use external tools effectively.             |
| **Security (Env Vars)**     | Uses environment variables for API keys and base URLs.                         | Keeps sensitive credentials out of code and supports different endpoints. |

## Conclusion

The **OpenAI Chat Backend** is the vital communication layer that allows Memento's Planner and Executor LLMs to interact with powerful AI models. It acts as a reliable messenger, handling all the complexities of sending messages, receiving responses, and robustly managing API interactions, including automatic retries. By abstracting these details, the `OpenAIBackend` ensures that the `HierarchicalClient` can focus on orchestrating the overall problem-solving process without worrying about the intricacies of LLM communication.



# Chapter 7: Code Interpreter Abstraction

Welcome back! In [Chapter 6: OpenAI Chat Backend](06_openai_chat_backend_.md), we explored how Memento's agents (the Planner and Executor LLMs) "think" and communicate with powerful Large Language Models like OpenAI's. These LLMs help Memento strategize and decide on actions.

Often, to execute these actions, Memento needs to run actual computer code. This could be Python scripts for data analysis, shell commands for file management, or even code in other languages. But running code introduces challenges:
*   **Security**: You don't want an AI running arbitrary code that could harm your system.
*   **Consistency**: Different types of code might need different environments (e.g., some Python code needs specific libraries, some shell commands might only work on Linux).
*   **Flexibility**: You might want to switch how code is run (e.g., from a basic local process to an isolated cloud sandbox) without re-writing the agent's core logic.

Imagine you're a chef, and you have several different "cooking stations" in your kitchen: a simple stovetop, a fancy professional oven, and a specialized outdoor grill. Each station can cook food, but they do it in different ways and are best for different tasks. You, the chef, don't want to learn a completely new set of instructions for *every single button and knob* on each station. You just want a standard way to say, "Cook this food!" and the station handles the details.

This is the problem **Code Interpreter Abstraction** solves for Memento.

## The Universal Cooking Station Interface for Code

The **Code Interpreter Abstraction** defines a common, standardized way for Memento to run code, no matter *how* that code is actually executed in the background. It's like having a universal control panel for all your cooking stations. You press the "Start Cooking" button, and the system intelligently picks the right station and runs it safely.

In Memento, the `code_agent` tool (which lives in `server/code_agent.py`) is often responsible for running code. This abstraction allows the `code_agent` to simply say, "Hey, run this Python code for me!" and then this code can be executed in various environments like:
*   A basic local process on your computer.
*   An isolated Docker container.
*   A secure, cloud-based E2B sandbox.

The `code_agent` doesn't need to know the specific technical details of how each of these environments works. It just uses the common interface, ensuring security, consistency, and flexibility.

## Key Concepts of Code Interpreter Abstraction

Let's break down the essential ideas:

*   **Interpreter**: This is the actual "engine" or "cooking station" that runs code. It takes a piece of code and executes it, returning the output.
    *   **Analogy**: Your stovetop, oven, or grill.
    *   **Examples in Memento**: `SubprocessInterpreter`, `DockerInterpreter`, `E2BInterpreter`.
*   **Abstraction (BaseInterpreter)**: This is the "universal control panel" or "standard set of instructions" that all interpreters must follow. It defines common methods like `run()` for executing code.
    *   **Analogy**: The "Start Cooking" button and "Set Temperature" dial that are the same across all your cooking stations.
    *   **Role**: Found in `server/interpreters/base.py`, it ensures that any interpreter (regardless of its internal workings) can be used interchangeably by Memento.
*   **Supported Code Types**: Interpreters also declare what kinds of "food" they can cook (e.g., Python scripts, Bash commands).
*   **Environment Isolation**: Many interpreters (especially Docker and E2B) aim to run code in a safe, isolated environment.
    *   **Analogy**: Each cooking station has its own separate fire extinguisher and ventilation system.

## How to Use the Code Interpreter Abstraction (from `code_agent`'s perspective)

In Memento, the `code_agent` (specifically the `_UnifiedWorkspaceSandbox` within `server/code_agent.py`) is the primary user of this abstraction. When the `HierarchicalClient` tells the `code_agent` to `execute_terminal_command`, the `code_agent` needs an interpreter.

Here’s how the `code_agent` uses the abstraction to run a simple Python command like `print("Hello Memento!")`:

1.  **Request from Executor**: The `HierarchicalClient`'s Executor asks the `code_exec` MCP Tool Server (our `server/code_agent.py`) to execute a command.
2.  **`code_agent` Gets an Interpreter**: The `code_agent` doesn't directly care if it's Docker or Subprocess. It requests an interpreter instance via its `_get_or_create_sandbox` function, which then handles creating the right `BaseInterpreter` implementation. By default, Memento might use `SubprocessInterpreter`.
3.  **Calling the `run()` Method**: The `code_agent` then simply calls the `run()` method on the interpreter instance, passing the code and its type.

Here’s a simplified view of how `code_agent.py` might set up and use an interpreter:

```python
# From server/code_agent.py (simplified)
from interpreters.interpreters import SubprocessInterpreter
# ... other imports ...

# Imagine this is inside the _UnifiedWorkspaceSandbox class
class _UnifiedWorkspaceSandbox:
    def __init__(self, workspace_dir: str, sandbox_type: str = "subprocess"):
        self.workspace_dir = workspace_dir
        # This is where the abstraction is used:
        # We initialize a concrete interpreter that adheres to BaseInterpreter
        if sandbox_type == "subprocess":
            self.interpreter = SubprocessInterpreter(workspace_dir=workspace_dir)
        # elif sandbox_type == "docker":
        #     self.interpreter = DockerInterpreter(...)
        # elif sandbox_type == "e2b":
        #     self.interpreter = E2BInterpreter(...)
        else:
            raise ValueError("Unsupported sandbox type")

    def execute_terminal_command(self, command: str) -> str:
        # The key: Calling the *abstract* run method, regardless of interpreter type
        result = self.interpreter.run(command, code_type="bash")
        return result

# Example of use (not actual code path, but illustrates the concept)
# sandbox_instance = _UnifiedWorkspaceSandbox(workspace_dir="/tmp/my_task_workspace", sandbox_type="subprocess")
# output = sandbox_instance.execute_terminal_command("ls -la")
# print(output) # Output: List of files in /tmp/my_task_workspace
```
**Explanation:**
*   The `_UnifiedWorkspaceSandbox` (simplified here) initializes a concrete `SubprocessInterpreter` instance.
*   When `execute_terminal_command` is called, it simply calls `self.interpreter.run()`. The `_UnifiedWorkspaceSandbox` doesn't need to know the internal details of how `SubprocessInterpreter` runs the command; it just trusts that the `run()` method will do the job.

This simple `run()` method is the core of the abstraction!

## Under the Hood: The Code Interpreter Abstraction Flow

Let's trace what happens when the `HierarchicalClient` wants to run `print(1 + 1)` using the default `SubprocessInterpreter`.

1.  **`HierarchicalClient` Needs Code Executed**: The `HierarchicalClient` from [Chapter 4: HierarchicalClient](04_hierarchicalclient_.md) gets a task from its Executor to run some code.
2.  **Calls `code_exec` Tool Server**: It sends a request to the `code_exec` MCP Tool Server (our `server/code_agent.py`) to call its `execute_terminal_command` tool with the code `print(1 + 1)` and `code_type='python'`.
3.  **`code_exec` Prepares Sandbox**: The `code_exec` server (specifically, its `execute_terminal_command` tool) uses helper functions like `_get_or_create_sandbox` to get an instance of `_UnifiedWorkspaceSandbox`. This sandbox then initializes an `Interpreter` (e.g., `SubprocessInterpreter`).
4.  **`_UnifiedWorkspaceSandbox` Calls `Interpreter.run()`**: The sandbox wrapper calls the generic `run()` method on its chosen interpreter instance.
5.  **Interpreter Executes Code**: The `SubprocessInterpreter` (or Docker, or E2B) receives the code and its type. It then uses its internal logic (e.g., `subprocess.Popen` for `SubprocessInterpreter`) to execute the code.
6.  **Results Flow Back**: The execution output (e.g., "2") is returned from the concrete interpreter to the `_UnifiedWorkspaceSandbox`, then to the `code_exec` MCP Tool Server, and finally back to the `HierarchicalClient`.

Here’s a simplified sequence diagram:

```mermaid
sequenceDiagram
    participant HierarchicalClient
    participant CodeAgentToolServer["Code Agent Tool Server (code_exec)"]
    participant UnifiedWorkspaceSandbox["_UnifiedWorkspaceSandbox"]
    participant BaseInterpreter["BaseInterpreter (Abstraction)"]
    participant SubprocessInterpreter["SubprocessInterpreter (Concrete)"]

    HierarchicalClient->>CodeAgentToolServer: Call execute_terminal_command('print(1+1)', 'python')
    CodeAgentToolServer->>UnifiedWorkspaceSandbox: Get or create sandbox instance
    UnifiedWorkspaceSandbox->>SubprocessInterpreter: Initialize SubprocessInterpreter
    UnifiedWorkspaceSandbox->>BaseInterpreter: Call run('print(1+1)', 'python')
    Note over SubprocessInterpreter: Implements run() for local execution
    SubprocessInterpreter->>SubprocessInterpreter: Executes 'python -c "print(1+1)"'
    SubprocessInterpreter-->>UnifiedWorkspaceSandbox: Returns output: "2"
    UnifiedWorkspaceSandbox-->>CodeAgentToolServer: Returns output: "2"
    CodeAgentToolServer-->>HierarchicalClient: Returns output: "2"
```

### Diving into the Code

Let's look at the actual code that makes this abstraction possible.

#### 1. The `BaseInterpreter` Abstract Class (`server/interpreters/base.py`)

This file defines the blueprint for all interpreters.

```python
# server/interpreters/base.py (simplified)
from abc import ABC, abstractmethod
from typing import List

class BaseInterpreter(ABC):
    """An abstract base class for code interpreters."""

    @abstractmethod
    def run(self, code: str, code_type: str) -> str:
        """Executes the given code based on its type."""
        pass

    @abstractmethod
    def supported_code_types(self) -> List[str]:
        """Provides supported code types by the interpreter."""
        pass

    # ... other abstract methods like update_action_space ...
```
**Explanation:**
*   `BaseInterpreter` is an `ABC` (Abstract Base Class), meaning you can't create an object directly from it.
*   `@abstractmethod` means any class that "inherits" from `BaseInterpreter` *must* provide its own version of the `run()` and `supported_code_types()` methods. This enforces the common interface.

#### 2. A Concrete Interpreter: `SubprocessInterpreter` (`server/interpreters/subprocess_interpreter.py`)

This is one of the "cooking stations" that implements the `BaseInterpreter` interface. It runs code using your system's command line.

```python
# server/interpreters/subprocess_interpreter.py (simplified)
import subprocess
import tempfile
from pathlib import Path
from typing import ClassVar, Dict, List
from .base import BaseInterpreter

class SubprocessInterpreter(BaseInterpreter):
    _CODE_TYPE_MAPPING: ClassVar[Dict[str, str]] = {"python": "python", "bash": "bash"}
    _CODE_EXTENSION_MAPPING: ClassVar[Dict[str, str]] = {"python": "py", "bash": "sh"}

    def __init__(self, workspace_dir: str = "", execution_timeout: int = 60):
        # ... initialization, like setting workspace_dir and timeout ...
        self.workspace_dir = workspace_dir

    def run(self, code: str, code_type: str) -> str:
        # Make sure code_type is supported
        mapped_code_type = self._CODE_TYPE_MAPPING.get(code_type)
        if not mapped_code_type:
            return f"Error: Unsupported code type '{code_type}'"

        # Create a temporary file to put the code into
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / f"temp_script.{self._CODE_EXTENSION_MAPPING[code_type]}"
            file_path.write_text(code, encoding='utf-8')

            # Build the command to execute
            cmd = [mapped_code_type, str(file_path)]

            # Run the command using subprocess
            proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                cwd=self.workspace_dir # Run in the task's workspace
            )
            stdout, stderr = proc.communicate(timeout=self.execution_timeout)

        result = stdout
        if stderr:
            result += f"\n(stderr: {stderr})"
        return result

    def supported_code_types(self) -> List[str]:
        return list(self._CODE_EXTENSION_MAPPING.keys())

    # ... other methods ...
```
**Explanation:**
*   `SubprocessInterpreter` inherits from `BaseInterpreter`, so it *must* implement `run()` and `supported_code_types()`.
*   Its `run()` method internally uses `subprocess.Popen` to execute the code. It creates a temporary file for the code, then runs it using the appropriate command (e.g., `python temp_script.py` or `bash temp_script.sh`).
*   Crucially, `cwd=self.workspace_dir` ensures the code runs in the correct, isolated directory provided by Memento.

#### 3. How `code_agent.py` Uses It (`server/code_agent.py`)

The `server/code_agent.py` script contains the `_UnifiedWorkspaceSandbox` class which, as seen before, acts as the manager of interpreter instances.

```python
# server/code_agent.py (simplified _UnifiedWorkspaceSandbox._initialize_interpreter)
from interpreters.interpreters import (
    DockerInterpreter,
    E2BInterpreter,
    SubprocessInterpreter,
)

class _UnifiedWorkspaceSandbox:
    # ... __init__ and other methods ...

    def _initialize_interpreter(self, sandbox_type: str, work_dir: str):
        """Initializes the correct interpreter based on configuration."""
        if sandbox_type == "docker":
            return DockerInterpreter(workspace_dir=work_dir) # Simplified
        elif sandbox_type == "e2b":
            return E2BInterpreter(workspace_dir=work_dir) # Simplified
        
        # Default to SubprocessInterpreter
        return SubprocessInterpreter(workspace_dir=work_dir)

    # The execute_terminal_command tool then calls:
    # result = self.interpreter.run(command, code_type="bash")
```
**Explanation:**
*   The `_initialize_interpreter` method (called during sandbox setup) decides which concrete `BaseInterpreter` implementation to create (`DockerInterpreter`, `E2BInterpreter`, or `SubprocessInterpreter`).
*   Regardless of which interpreter is chosen, the `_UnifiedWorkspaceSandbox` simply stores it as `self.interpreter`.
*   Later, when a tool (like `execute_terminal_command`) needs to run code, it simply calls `self.interpreter.run()`, relying on the abstraction.

This architecture means that if Memento wants to add a new interpreter type (e.g., a "Google Cloud Sandbox Interpreter"), it just needs to create a new class that inherits from `BaseInterpreter` and implements its methods. The `code_agent`'s core logic remains unchanged!

## Benefits of Code Interpreter Abstraction

| Feature                  | Description                                                                                             | Benefit for Memento Agents                                                                    |
| :----------------------- | :------------------------------------------------------------------------------------------------------ | :-------------------------------------------------------------------------------------------- |
| **Consistency**          | All interpreters expose a common `run()` method and `supported_code_types()`.                           | The `code_agent` interacts with code execution in a single, standardized way.                 |
| **Flexibility**          | Different backend "engines" (Subprocess, Docker, E2B) can be swapped in or out easily.                | Memento can adapt to various environments or security needs without code changes.           |
| **Security & Isolation** | Enables the use of isolated environments (like Docker or E2B) for code execution.                         | Protects the host system from potentially malicious or buggy agent-generated code.            |
| **Simplified Development** | Tool developers (like `code_agent`) don't need to learn complex specifics of each execution environment. | Focus on the task at hand rather than low-level system interactions.                          |
| **Extensibility**        | Easy to add new types of code interpreters by adhering to the `BaseInterpreter` interface.               | Memento's capabilities can expand to new execution platforms seamlessly.                      |

## Conclusion

The **Code Interpreter Abstraction** is a crucial design pattern in Memento, providing a consistent, flexible, and secure way for AI agents to execute code. By defining a common interface (`BaseInterpreter`), Memento can leverage various execution environments—from simple local processes to powerful cloud-based sandboxes—without coupling its core logic to the specifics of each. This modularity ensures Memento agents are robust, adaptable, and safe when interacting with code.

# Chapter 8: Workspace Management (Code Agent)

Welcome back, Memento developer! In [Chapter 7: Code Interpreter Abstraction](07_code_interpreter_abstraction_.md), we learned how Memento intelligently uses different "cooking stations" (interpreters) to run code safely and flexibly. We saw that no matter which interpreter is chosen, Memento uses a consistent way to say, "Run this code!"

Now, imagine our AI chef is preparing a big meal (a complex task). They have a dedicated cutting board, pots, and ingredients for *this specific dish*. They don't want the ingredients for dessert mixing with the main course, nor do they want to lose their chopped vegetables if they step away for a moment. They need an organized, personal space for each cooking task that stays ready until the dish is complete.

This is the challenge **Workspace Management** solves for Memento's `code_agent`.

## Your AI Agent's Personal, Clean Desk

When Memento's `code_agent` needs to run commands, create files, or analyze data, it needs a dedicated, isolated place to do all of its work for a particular task. This dedicated place is called a **workspace**.

**The Problem Memento Solves:** Without proper workspace management, different tasks could accidentally interfere with each other. If Agent A creates `output.txt` and Agent B also creates `output.txt` for a different task, one might overwrite the other's work! Also, if an agent runs a script that creates several temporary files, those files should be easily found and managed for *that specific task*, and not clutter up other tasks' environments.

**Workspace Management** ensures that every time the `code_agent` runs commands or scripts, they operate within a dedicated and isolated directory for each task. It's like giving each project its own clean desk and set of files. This dedicated "desk" also "remembers" everything on it, so files created in one step are still there for the next step of the *same* task.

## Key Concepts of Workspace Management (Code Agent)

Let's break down the essential ideas:

*   **Dedicated Workspace:** Each major task (like "Analyze sales data") gets its own unique directory on your computer. This is its "clean desk."
    *   **Analogy:** A separate folder on your computer for each school project.
*   **Isolation:** Work done for one task stays strictly within its own workspace and doesn't affect other tasks' workspaces.
    *   **Analogy:** Keeping your math homework in your math folder and your science project in your science folder.
*   **Persistence:** Files and changes made in the workspace remain there across multiple code execution steps for the *same task*.
    *   **Analogy:** If you save a document in your project folder, it's still there when you open the folder again tomorrow.
*   **File Operations:** The `code_agent` provides specific tools to interact with this workspace, such as writing new files, reading existing ones, listing what's there, and getting information about it.
    *   **Analogy:** Actions like "create new document," "open document," "see all files," "check folder size."

## How to Use Workspace Management Tools (from Agent's Perspective)

The `code_agent` (which is an [MCP Tool Server (Generic)](05_mcp_tool_server__generic__.md) called `code_exec` in `server/code_agent.py`) provides several tools for managing files within a task's workspace. The Executor LLM (guided by the Planner) decides when and how to use these tools.

Let's imagine a task: "Calculate the average of numbers in `data.csv` and save the result."

Here's how an agent would use the `code_agent`'s workspace tools:

1.  **Write the Data:** First, the agent needs to put the `data.csv` file into its workspace.
    ```python
    # Agent calls the 'code_exec' tool:
    # write_workspace_file(filename="data.csv", content="10,20,30,40,50")
    print("Agent: Writing data.csv...")
    # This creates a file named 'data.csv' inside the task's unique workspace directory.
    ```
    **Explanation:** The `write_workspace_file` tool creates a new file (or overwrites an existing one) in the current task's workspace.
2.  **Write the Python Script:** Next, the agent writes a Python script to process this data.
    ```python
    # Agent calls the 'code_exec' tool:
    # write_workspace_file(filename="average_calculator.py", content="""
    # import pandas as pd
    # df = pd.read_csv('data.csv', header=None)
    # average = df.iloc[0].mean()
    # with open('average_result.txt', 'w') as f:
    #     f.write(f'Average: {average}')
    # """)
    print("Agent: Writing average_calculator.py...")
    # This creates the Python script in the *same* workspace as data.csv.
    ```
    **Explanation:** Another call to `write_workspace_file` places the Python code in the workspace.
3.  **Execute the Script:** Now, the agent runs the Python script using the terminal command tool.
    ```python
    # Agent calls the 'code_exec' tool:
    # execute_terminal_command(command="python average_calculator.py")
    print("Agent: Running average_calculator.py...")
    # The script runs within the workspace, so it can easily find data.csv
    # and save average_result.txt in the same place.
    ```
    **Explanation:** The `execute_terminal_command` tool (which uses the [Code Interpreter Abstraction](07_code_interpreter_abstraction_.md) internally) runs the command directly within the task's workspace.
4.  **List Files (Optional):** To check what files are now in the workspace, including the newly created `average_result.txt`.
    ```python
    # Agent calls the 'code_exec' tool:
    # list_workspace_files()
    print("Agent: Listing files in workspace...")
    # Output might show:
    # 📁 workspace
    # ├── 📄 data.csv (20 bytes, 2023-10-27 10:00:00)
    # ├── 📄 average_calculator.py (150 bytes, 2023-10-27 10:01:00)
    # └── 📄 average_result.txt (15 bytes, 2023-10-27 10:01:05)
    ```
    **Explanation:** The `list_workspace_files` tool shows a clear, organized view of all files and directories inside the current task's workspace.
5.  **Read the Result:** Finally, the agent reads the output file to get the answer.
    ```python
    # Agent calls the 'code_exec' tool:
    # read_workspace_file(filename="average_result.txt")
    print("Agent: Reading average_result.txt...")
    # Output: Average: 30.0
    ```
    **Explanation:** The `read_workspace_file` tool fetches the content of a specific file from the workspace.

All these actions happen in *one consistent place* for the entire duration of the task, thanks to workspace management.

## Under the Hood: How Workspace Management Works

When the `HierarchicalClient` (our main conductor from [Chapter 4: HierarchicalClient](04_hierarchicalclient_.md)) kicks off a new task, it generates a unique `task_cache_dir` for it. This directory acts as the root for all files related to that specific task. Inside this `task_cache_dir`, there's a special subdirectory named `workspace/`. This `workspace/` is the dedicated "clean desk" for the `code_agent`.

Let's trace what happens when the `HierarchicalClient` needs to `write_workspace_file("my_script.py", "print('hello')")`:

1.  **`HierarchicalClient` Delegates:** The `HierarchicalClient` (via the Executor LLM) decides to call the `write_workspace_file` tool from the `code_exec` server. It passes the filename, content, and the `task_cache_dir` (e.g., `agent_cache/task_abc123/`).
2.  **`code_exec` Server Receives:** The `code_exec` MCP Tool Server (running `server/code_agent.py`) receives this request.
3.  **Find or Create Workspace:** The server calls a helper function, `_get_workspace_dir`, using the `task_cache_dir`. This function constructs the full path to the dedicated workspace (e.g., `agent_cache/task_abc123/workspace/`) and ensures it exists.
4.  **Normalize Filename:** To prevent security issues, the filename is first "normalized" using `_normalize_filename` to remove any tricky path characters (like `../`) that could try to escape the workspace.
5.  **Write the File:** The tool then uses standard Python file operations to write the provided content into `agent_cache/task_abc123/workspace/my_script.py`.
6.  **Persistence:** Importantly, the `code_agent` keeps track of *sandbox instances* (which hold the interpreters and workspace state) in a global dictionary (`_task_sandboxes`). This means if the same `task_cache_dir` is used again later in the same overall task, the `code_agent` will use the *same sandbox instance* and therefore the *same workspace*, preserving all files.
7.  **Result Back:** A success message is sent back to the `HierarchicalClient`.

Here’s a simplified sequence diagram for writing a file:

```mermaid
sequenceDiagram
    participant HierarchicalClient
    participant CodeAgentToolServer["Code Agent Tool Server"]
    participant _get_workspace_dir
    participant TaskCacheDir["agent_cache/task_xyz/"]
    participant WorkspaceDir["workspace/"]

    HierarchicalClient->>CodeAgentToolServer: call write_workspace_file("script.py", "...", task_cache_dir="agent_cache/task_xyz/")
    CodeAgentToolServer->>_get_workspace_dir: (task_cache_dir="agent_cache/task_xyz/")
    _get_workspace_dir->>TaskCacheDir: Check if exists
    TaskCacheDir->>WorkspaceDir: Ensure workspace/ exists
    _get_workspace_dir-->>CodeAgentToolServer: Return full workspace path (e.g., ".../task_xyz/workspace/")
    CodeAgentToolServer->>WorkspaceDir: Write "script.py" content
    WorkspaceDir-->>CodeAgentToolServer: File written successfully
    CodeAgentToolServer-->>HierarchicalClient: Return "File CREATED: script.py"
```

### Diving into the Code (`server/code_agent.py`)

The `server/code_agent.py` script is where all the `code_agent`'s workspace management tools and logic reside.

#### 1. Getting the Workspace Directory (`_get_workspace_dir`)

This function is critical because it ensures every operation happens in the correct, isolated directory for the given task.

```python
# server/code_agent.py (simplified)
import os
from pathlib import Path

def _get_workspace_dir(task_cache_dir: str | None = None) -> str:
    """
    Get or create the unified workspace directory for a task.
    Ensures a dedicated 'workspace/' subdirectory exists within task_cache_dir.
    """
    if not task_cache_dir:
        raise ValueError("task_cache_dir must be provided to locate the workspace.")

    workspace_dir = Path(task_cache_dir) / "workspace"
    workspace_dir.mkdir(parents=True, exist_ok=True) # Create if it doesn't exist
    return str(workspace_dir)
```
**Explanation:** This function takes the `task_cache_dir` (which Memento generates and passes for each task) and constructs a `Path` object to create a `workspace/` subdirectory within it. `mkdir(parents=True, exist_ok=True)` means it will create any missing parent folders and won't throw an error if the directory already exists.

#### 2. Writing Files (`write_workspace_file`)

This is one of the core tools agents use to place files into their workspace.

```python
# server/code_agent.py (simplified)
from mcp.server.fastmcp import FastMCP
# ... other imports ...

mcp = FastMCP("code_exec") # Our FastMCP server instance

@mcp.tool()
async def write_workspace_file(filename: str, content: str, task_cache_dir: str | None = None) -> str:
    """
    Write content to a file in workspace directory. Creates or OVERWRITES.
    """
    workspace_dir = _get_workspace_dir(task_cache_dir) # Get the task's dedicated workspace
    
    # Sanitize filename to prevent directory traversal attacks (e.g., "filename=../../malicious.txt")
    normalized_filename = _normalize_filename(filename) 
    
    file_path = Path(workspace_dir) / normalized_filename # Full path to the file
    
    file_existed = file_path.exists() # Check if it existed before writing

    try:
        file_path.write_text(content, encoding="utf-8") # Write the content
        
        return (f"✅ File {'OVERWRITTEN' if file_existed else 'CREATED'}: {filename}\n"
                f"📁 Workspace: {workspace_dir}\n"
                f"📊 Size: {len(content)} characters")
        
    except Exception as e:
        return f"❌ Failed to write file {filename}: {e}"
```
**Explanation:**
*   The `@mcp.tool()` decorator makes this function available as an MCP tool.
*   It first calls `_get_workspace_dir` to get the correct path.
*   `_normalize_filename(filename)` is a crucial security step that cleans up the filename, ensuring the agent can't try to write files outside its designated workspace.
*   `file_path.write_text(content, encoding="utf-8")` is the standard Python way to write the file's content.
*   The tool returns a clear success or error message.

#### 3. Other Workspace Tools

The `code_agent` offers a suite of tools, all built on the same `_get_workspace_dir` foundation:

| Tool Function                   | Description                                                                                                                                                                             |
| :------------------------------ | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `write_workspace_file`          | Creates or overwrites a file with provided content.                                                                                                                                     |
| `read_workspace_file`           | Reads and returns the content of a specified file. (It intelligently handles text vs. binary files and truncates large files for display.)                                              |
| `list_workspace_files`          | Provides a tree-like listing of all files and directories in the workspace, including their sizes and modification dates.                                                               |
| `execute_terminal_command`      | Executes a shell command (like `python script.py` or `ls -la`) within the task's workspace, using the [Code Interpreter Abstraction](07_code_interpreter_abstraction_.md).             |
| `get_workspace_info`            | Gives a summary of the workspace, including total file count, total size, and file type distribution.                                                                                   |
| `get_workspace_structure`       | Provides a more detailed, formatted list of files with their types, sizes, and modification times, similar to `list_workspace_files` but with more specific data.                        |

All these tools ensure that the agent can interact with its files in a structured, safe, and persistent manner.

#### 4. Ensuring Persistence (`_task_sandboxes` and `_get_or_create_sandbox`)

To make sure the workspace's state (its files) persists across multiple tool calls within the same task, the `code_agent` uses a global cache for its sandbox instances:

```python
# server/code_agent.py (simplified)
# Global sandbox instances per task (for environment persistence)
_task_sandboxes: Dict[str, _UnifiedWorkspaceSandbox] = {}

def _get_or_create_sandbox(
    workspace_dir: str,
    sandbox: str,
    verbose: bool,
    unsafe_mode: bool,
    import_whitelist: Optional[List[str]] = None
) -> _UnifiedWorkspaceSandbox:
    """
    Get the existing sandbox for the workspace or create a new one.
    This ensures the same sandbox (and thus workspace state) is used for a given task.
    """
    global _task_sandboxes
    if workspace_dir not in _task_sandboxes: # If this workspace hasn't been used yet
        _task_sandboxes[workspace_dir] = _UnifiedWorkspaceSandbox( # Create a new one
            workspace_dir=workspace_dir,
            sandbox=sandbox, # e.g., "subprocess", "docker"
            verbose=verbose,
            unsafe_mode=unsafe_mode,
            import_whitelist=import_whitelist,
        )
    return _task_sandboxes[workspace_dir] # Return the existing or newly created sandbox
```
**Explanation:**
*   `_task_sandboxes` is a dictionary that maps each unique `workspace_dir` (derived from `task_cache_dir`) to an instance of `_UnifiedWorkspaceSandbox`.
*   The `_UnifiedWorkspaceSandbox` is what holds the [Code Interpreter Abstraction](07_code_interpreter_abstraction_.md) (like `SubprocessInterpreter`) and the reference to the `workspace_dir`.
*   By caching these sandbox instances, Memento ensures that if the agent makes a call to `write_workspace_file`, then `execute_terminal_command`, and then `read_workspace_file` – all for the *same task* – they will all interact with the *exact same physical workspace directory* and its contents. This is how persistence is achieved.

## Benefits of Workspace Management (Code Agent)

| Feature           | Description                                                                          | Benefit for Memento Agents                                                |
| :---------------- | :----------------------------------------------------------------------------------- | :------------------------------------------------------------------------ |
| **Isolation**     | Each task gets its own unique, dedicated workspace directory.                        | Prevents tasks from interfering with or overwriting each other's files.   |
| **Persistence**   | Files and state within a workspace remain for the entire task.                       | Allows multi-step operations (create file, run script, read result).      |
| **Security**      | Filenames are sanitized, and operations are contained within the designated path.    | Protects the host system from malicious or accidental file system changes. |
| **Clarity**       | Provides tools to list, read, and get info about workspace contents.                 | Agent can easily understand its environment and debug its own work.        |
| **Stateful Ops**  | Enables complex workflows requiring a consistent file system state.                  | Agent can build up complex solutions, saving intermediate results.        |
| **Simplicity**    | Agents use simple filenames; `code_agent` handles the full path management.          | Simplifies the agent's reasoning about file interactions.                 |

## Conclusion

**Workspace Management** for the `code_agent` is fundamental to building robust and reliable Memento agents. By providing a dedicated, isolated, and persistent "clean desk" for each task, Memento ensures that its agents can confidently create, modify, execute, and retrieve files without fear of interference or losing their work. This powerful capability allows agents to tackle complex, multi-step problems that require intricate file system interactions, making Memento truly capable of real-world problem-solving.


