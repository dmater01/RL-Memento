Memento Framework Brownfield Enhancement PRD
Intro Project Analysis and Context
Existing Project Overview
Analysis Source: This PRD is based on the analysis of the existing Memento Framework, as documented in the Memento Framework Brownfield Architecture Document.

Current Project State: The framework currently operates as an LLM-driven planner-executor system. It uses a GPT-4.1 meta-planner to generate JSON task plans, which are then executed by an "o3" engine using MCP tools. The intended reinforcement learning component, HybridPlanner, is currently an un-integrated placeholder.

Available Documentation Analysis
Project analysis from the document-project task is available. I will be referencing the following documented aspects of the existing system:

High-Level Architecture & Technical Summary

Actual Tech Stack

Source Tree and Module Organization

Technical Debt and Known Issues (including the un-integrated HybridPlanner)

Integration Points and External Dependencies

Enhancement Scope Definition
Enhancement Type:

[x] New Feature Addition

[x] Major Feature Modification (replacing the core planning loop)

[x] Technology Stack Upgrade (from LLM-only to hybrid case-based reasoning)

Enhancement Description: To add a Case Memory System for reinforcement learning. This system will replace the placeholder RLModel, integrate the HybridPlanner into the main execution loop, capture state-action-reward tuples from completed tasks, and use case-based reasoning to improve future planning.

Impact Assessment:

[x] Major Impact (architectural changes required)

Goals and Background Context
Goals:

Enable the Memento framework to learn from past task execution experiences.

Improve future planning decisions by retrieving and reasoning from relevant past cases.

Replace the placeholder RLModel with a functional case-based reasoning system.

Integrate the HybridPlanner as the primary decision-making component in the agent.py control loop.

Background Context: The current system relies on a static GPT-4.1 meta-planner, which does not adapt or improve based on its performance. By introducing a Case Memory System, the framework will gain the ability to learn and refine its strategies over time, moving from a purely instructional model to an experiential one. This enhancement is the first step toward implementing a true reinforcement learning capability.

Change Log
Change	Date	Version	Description	Author
Initial Enhancement Definition	2025-09-10	1.0	Initial PRD for Case Memory System	John
Requirements
Functional
FR1: Case Representation: A "case" must be a structured, versioned tuple representing (state, action, reward). The state representation must include query context, available tools, and relevant conversation history.

FR2: Experience Capture: After a task sequence completes, the system must automatically generate and persist a new case. The reward calculation will initially be binary (success/failure), with the design accommodating future efficiency metrics.

FR3: Case Storage: The Case Memory System must provide a persistent storage mechanism for all captured cases.

FR4: Planner Integration: The main planner-executor loop in client/agent.py must be modified to invoke the HybridPlanner.

FR5: Case Retrieval: The HybridPlanner must query the Case Memory System with the current state to retrieve a set of relevant past cases.

FR6: Case-Based Reasoning: The HybridPlanner must use retrieved cases to inform its plan generation, weighting recent successful cases more heavily.

FR7: Fallback Mechanism: If no relevant cases are found, the HybridPlanner must fall back to the GPT-4.1 meta-planner.

FR8: Case Similarity Scoring: The system must implement similarity algorithms (e.g., semantic search on vector embeddings) to rank retrieved cases by relevance.

FR9: Case Quality Filtering: The system must distinguish between high-quality successful cases and marginal successes during retrieval, using structured metadata.

Non-Functional
NFR1: Performance: The HybridPlanner's planning time must not exceed the baseline GPT-4.1 planning time by more than 50% on average.

NFR2: Scalability: The Case Memory System must efficiently store and retrieve from 10,000+ cases. The design should include considerations for long-term case pruning or archival strategies.

NFR3: Persistence: The case memory must be stored on disk and persist across system restarts.

NFR4: Measurability: The system must log metrics for case hit/miss rates, similarity score distributions, and planning decision attribution (case-guided vs. fallback) to measure performance.

Compatibility Requirements
CR1: Executor Compatibility: The plan format from the HybridPlanner must be a JSON object compatible with the "o3" executor.

CR2: Tool Compatibility: The action component of a case must be compatible with the existing MCP tools.

CR3: History Logging: The new planning system must not disrupt the existing self.shared_history logging mechanism.

Technical Constraints and Integration Requirements
Existing Technology Stack
This enhancement will be built upon the existing Python-based project technology stack.

Integration Approach
Database Integration Strategy: The system will use a hybrid storage model: a lightweight vector database (Chroma or FAISS) for semantic state similarity search, and SQLite for structured metadata to enable filtering by reward, recency, etc.

API Integration Strategy: This will be a direct Python module integration within the client/ directory.

Code Organization and Standards
File Structure Approach: New modules (e.g., case_memory_system.py) will be located within the client/ directory.

Deployment and Operations
Deployment Strategy: The enhancement will be deployed behind a feature flag to allow for safe A/B testing and rollback. A "learning mode" flag will also be implemented to disable case writing during initial testing.

Risk Assessment and Mitigation
Technical Risks: Performance overhead from case retrieval; poor case quality leading to bad recommendations; scalability of the retrieval algorithm.

Integration Risks: Modifying the core planning loop in agent.py is a high-risk change.

Data Risks: The case format may need to evolve. Case data could become corrupted. Duplicate cases could bloat storage.

Mitigation Strategies:

Use a feature flag for safe rollout and rollback.

Implement case quality filtering and a robust reward mechanism.

Benchmark retrieval performance and plan for archival.

Version the case schema from day one to allow for a data migration strategy.

Implement corruption/recovery mechanisms for the case storage.

Develop a case deduplication strategy.

Epic and Story Structure
Epic 1: Case Memory System for Reinforcement Learning
Epic Goal: To implement an end-to-end case-based memory system that allows the Memento Framework to learn from past experiences, replacing the static LLM planner with an adaptive, hybrid model that improves over time.

Stories
Story 1.0: Case Schema Definition: As a System Architect, I want to define a versioned data schema for the (state, action, reward) tuple, so that we have a consistent and evolvable format for storing experiences.

Story 1.1: Foundational Case Storage: As a System Developer, I want to set up the hybrid case storage mechanism (Chroma/FAISS + SQLite), including deduplication and recovery logic, so that case tuples can be persistently and reliably stored.

Story 1.2: Experience Capture and Case Creation: As a System Developer, I want to implement a post-execution hook in agent.py that captures task outcomes, calculates a reward (initially binary), and saves the formatted case tuple to storage.

Story 1.3: Case Retrieval and Similarity Scoring: As a Machine Learning Engineer, I want to implement the case retrieval logic, including similarity threshold tuning and quality filtering, to find and rank the most relevant past cases for a given state.

Story 1.4a: Feature Flag and Fallback Implementation: As a System Developer, I want to implement a feature flag and robust fallback logic in agent.py so that the system can safely revert to the GPT-4.1 planner if the HybridPlanner fails or is disabled.

Story 1.4b: Hybrid Planner Activation: As a System Developer, I want to activate the HybridPlanner within the agent.py control loop (behind the feature flag) so it can use retrieved cases to generate plans.

Story 1.5: System Monitoring and Performance Analytics: As a Platform Engineer, I want to implement logging for key metrics (hit/miss rates, similarity scores, decision attribution) so that we can measure the learning system's effectiveness.

Story 1.6: Integration Testing and Validation: As a QA Engineer, I want to create an end-to-end integration test suite that validates the entire learning loop and verifies the feature flag and rollback strategy function correctly.
