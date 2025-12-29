Of course. Based on the information provided, here is the documentation of the Memento Framework's current state. This will serve as our architectural baseline for designing the Case Memory System integration.

-----

# Memento Framework Brownfield Architecture Document

## Introduction

This document captures the **current state** of the Memento Framework codebase. It serves as a reference for AI agents and developers working on the enhancement to integrate a Case Memory System for reinforcement learning. This document describes what exists today, including unimplemented components and workflow gaps, to ensure the new system is designed effectively.

### Document Scope

Focused on areas relevant to replacing the current planning model with a case-based reasoning `HybridPlanner`.

### Change Log

| Date         | Version | Description                 | Author  |
| :----------- | :------ | :-------------------------- | :------ |
| 2025-09-10 | 1.0     | Initial brownfield analysis | Winston |

## High-Level Architecture

### Technical Summary

The Memento Framework currently operates as a standard LLM-driven planner-executor system. The primary control loop, located in `client/agent.py`, utilizes a GPT-4.1 meta-planner to generate JSON-based task plans. These plans are then executed by an engine ("o3") which leverages a suite of MCP tools available from the `server/`. The `client/hybrid_planner.py` component, intended for reinforcement learning, exists as a placeholder and is **not currently integrated** into the main execution loop.

### Actual Tech Stack

| Category         | Technology / Component        | Notes                                                              |
| :--------------- | :---------------------------- | :----------------------------------------------------------------- |
| Language         | Python                        | Inferred from file extensions (`.py`).                             |
| Planning         | GPT-4.1 Meta-Planner          | External dependency; generates JSON task plans.                    |
| Execution        | "o3" Executor                 | Runs tasks defined in the JSON plan.                               |
| Tooling          | MCP Tool Servers              | Located in the `server/` directory, provides agent capabilities.   |
| State Management | `self.shared_history`         | Stores conversation and tool results as role/content pairs.        |
| RL Component     | `HybridPlanner` / `RLModel`   | **Placeholder only.** Not integrated into the current workflow.    |

### Repository Structure Reality Check

  * **Type**: Inferred to be a client-server monorepo.
  * **Notable**: Clear separation between the client-side agent logic and the server-side tools.

## Source Tree and Module Organization

### Project Structure (Actual)

```text
memento-framework/
├── client/
│   ├── agent.py          # Main planner-executor loop (HierarchicalClient)
│   └── hybrid_planner.py # Placeholder for RL-based planning (NOT USED)
└── server/                 # Contains MCP tool servers (agent capabilities)
```

### Key Modules and Their Purpose

  * **`client/agent.py`**: Contains the `HierarchicalClient` class. This is the core of the current system, responsible for invoking the GPT-4.1 meta-planner and directing the o3 executor to run the resulting JSON plan.
  * **`client/hybrid_planner.py`**: Currently a non-functional placeholder. It contains the `HybridPlanner` class and a stubbed `RLModel` class whose `predict()` method only returns random scores. It is **not called** by `agent.py`.
  * **`server/`**: This directory houses the MCP (Memento Communication Protocol) tools that the o3 executor uses to perform actions in the environment.

## Technical Debt and Known Issues

### Critical Technical Debt

1.  **Unintegrated Hybrid Planner**: The `hybrid_planner.py` file is entirely disconnected from the main application flow. The core logic in `agent.py` must be refactored to call it.
2.  **Placeholder RL Model**: The `RLModel` within `hybrid_planner.py` is a stub. Its `predict()` method returns random scores, providing no actual intelligence. This component needs a complete replacement with the Case Memory System.
3.  **No Structured Experience Capture**: The current system logs execution results to `self.shared_history` and `exec_msgs`, but there is no mechanism to parse this history into structured `state-action-reward` tuples required for reinforcement learning.

## Integration Points and External Dependencies

### External Services

| Service | Purpose | Integration Type | Key Files |
| :--- | :--- | :--- | :--- |
| GPT-4.1 | Meta-Planning | REST API | `client/agent.py` |

### Internal Integration Points

The current data flow is linear:

1.  The `HierarchicalClient` in `agent.py` sends a planning request to the GPT-4.1 meta-planner.
2.  GPT-4.1 returns a JSON plan.
3.  The `HierarchicalClient` passes tasks from the plan to the "o3" executor.
4.  The "o3" executor calls the appropriate tools from `server/`.
5.  Results from the executor (`exec_msgs`) are appended to `self.shared_history`.

## Enhancement Impact Analysis

### Files That Will Need Modification

  * `client/agent.py`: The main planner-executor loop must be modified to call `HybridPlanner.get_best_plan()` instead of the GPT-4.1 meta-planner. It also needs a new mechanism to capture the final results of a task execution to feed into the Case Memory System.
  * `client/hybrid_planner.py`: The placeholder `RLModel` needs to be replaced with the new Case Memory System. The `get_best_plan()` logic needs to be implemented to use the retrieved cases to inform its planning decisions.

### New Files/Modules Needed

  * `client/case_memory_system.py` (suggested): A new module to handle the storage, retrieval, and reasoning logic for the experience tuples. This will likely contain classes for:
      * **CaseStorage**: Manages the persistence of `state-action-reward` tuples.
      * **CaseRetriever**: Implements the logic for finding relevant past cases based on the current state.
      * **CaseRecommender**: Uses retrieved cases to suggest a plan or action.

### Integration Considerations

  * A new post-execution hook is required in `agent.py` to capture the outcome and construct the `state-action-reward` tuple.
  * The `HybridPlanner` will become the central decision-making component, taking the current state from `HierarchicalClient` and using the new `CaseMemorySystem` to generate a plan.
  * The data structure for `state`, `action`, and `reward` needs to be formally defined to ensure consistent storage and retrieval.
