# Memento Case Memory System - Technical User Guide

## Overview

The Memento Case Memory System enables AI agents and chatbots to learn from experience without parameter updates. This guide provides comprehensive instructions for implementing, configuring, and using the case-based learning system for various applications.

## Architecture Components

### Core Classes

#### 1. CaseStorage
The primary interface for storing and retrieving experiences.

```python
from case_storage import CaseStorage
from schemas.case_schema import State, CaseTupleV1

# Initialize with custom storage path
storage = CaseStorage(storage_path="my_bot_cases.pkl", max_cases=5000)
```

#### 2. State Schema
Represents the context when an action was taken.

```python
state = State(
    query="User's question or request",
    tools=["list", "of", "available", "tools"],
    history=[{"role": "user", "content": "conversation history"}]
)
```

#### 3. CaseTupleV1
The experience tuple storing state, action, and outcome.

```python
case = CaseTupleV1(
    state=state,
    action={"type": "response", "content": "action taken"},
    reward=1.0  # Success score: 0.0-1.0
)
```

## Implementation Guide

### Basic Chatbot Setup

#### Step 1: Initialize Case Memory System

```python
import asyncio
from case_storage import CaseStorage
from schemas.case_schema import State, CaseTupleV1

class MemoryBot:
    def __init__(self, bot_name="assistant"):
        self.storage = CaseStorage(f"{bot_name}_cases.pkl")
        self.current_conversation = []
        
    async def respond(self, user_message):
        # Create state representation
        state = State(
            query=user_message,
            tools=["chat", "knowledge_retrieval"],
            history=self.current_conversation[-10:]  # Last 10 exchanges
        )
        
        # Retrieve similar past experiences
        similar_cases = await self.storage.retrieve_similar_cases(
            user_message, k=3
        )
        
        # Generate response using case guidance
        response = await self.generate_response(user_message, similar_cases)
        
        # Update conversation history
        self.current_conversation.extend([
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": response}
        ])
        
        return response
```

#### Step 2: Response Generation with Case Guidance

```python
async def generate_response(self, query, similar_cases):
    # Analyze similar cases for patterns
    successful_patterns = [
        case for case in similar_cases 
        if case['success'] and case['similarity_score'] > 0.3
    ]
    
    if successful_patterns:
        # Use patterns from successful cases
        pattern_guidance = self.extract_patterns(successful_patterns)
        response = await self.llm_generate(query, pattern_guidance)
    else:
        # No similar cases, use default approach
        response = await self.llm_generate(query)
    
    return response

def extract_patterns(self, successful_cases):
    """Extract common patterns from successful cases"""
    patterns = {
        'response_length': [],
        'response_style': [],
        'key_phrases': []
    }
    
    for case in successful_cases:
        action = case['action']
        patterns['response_length'].append(len(action.get('content', '')))
        # Add more pattern analysis here
    
    return patterns
```

#### Step 3: Experience Capture and Learning

```python
async def learn_from_interaction(self, user_message, bot_response, feedback):
    """Capture experience for future learning"""
    
    # Calculate reward based on feedback
    reward = self.calculate_reward(feedback)
    
    # Create case tuple
    state = State(
        query=user_message,
        tools=["chat"],
        history=self.current_conversation[-10:]
    )
    
    action = {
        "type": "chat_response",
        "content": bot_response,
        "length": len(bot_response),
        "timestamp": time.time()
    }
    
    case = CaseTupleV1(state=state, action=action, reward=reward)
    
    # Store for future retrieval
    await self.storage.add_case(case)

def calculate_reward(self, feedback):
    """Convert user feedback to reward score"""
    if feedback.get('thumbs_up'):
        return 1.0
    elif feedback.get('thumbs_down'):
        return 0.0
    elif feedback.get('rating'):
        return feedback['rating'] / 5.0  # Convert 1-5 to 0-1
    else:
        return 0.5  # Neutral if no explicit feedback
```

## Advanced Configuration

### Custom State Representations

For specialized applications, extend the State schema:

```python
from dataclasses import dataclass
from typing import List, Dict, Any, Optional

@dataclass
class CustomBotState(State):
    """Extended state for specialized chatbots"""
    user_id: str
    session_id: str
    user_preferences: Dict[str, Any]
    conversation_topic: Optional[str] = None
    user_emotion: Optional[str] = None
    context_tags: List[str] = None

# Usage
state = CustomBotState(
    query=user_message,
    tools=available_tools,
    history=conversation_history,
    user_id="user123",
    session_id="session456",
    user_preferences={"language": "en", "formality": "casual"},
    conversation_topic="technical_support",
    user_emotion="frustrated"
)
```

### Multi-Modal Case Storage

For applications handling different types of interactions:

```python
class MultiModalStorage(CaseStorage):
    def __init__(self, storage_path="multimodal_cases.pkl"):
        super().__init__(storage_path)
        self.modalities = {
            'text': [],
            'code': [],
            'math': [],
            'creative': []
        }
    
    async def add_case(self, case, modality="text"):
        """Store case with modality classification"""
        case.modality = modality
        await super().add_case(case)
        
    async def retrieve_by_modality(self, query, modality, k=4):
        """Retrieve cases from specific modality"""
        modality_cases = [
            case for case in self.cases 
            if getattr(case, 'modality', 'text') == modality
        ]
        
        # Apply similarity search within modality
        return await self._similarity_search(query, modality_cases, k)
```

### Learning Strategies

#### Conservative Learning (High Precision)
```python
class ConservativeBot(MemoryBot):
    async def retrieve_similar_cases(self, query, min_similarity=0.7):
        """Only use high-confidence cases"""
        cases = await self.storage.retrieve_similar_cases(query, k=10)
        return [c for c in cases if c['similarity_score'] >= min_similarity]
```

#### Exploratory Learning (High Recall)
```python
class ExploratoryBot(MemoryBot):
    async def generate_response(self, query, similar_cases):
        """Use diverse cases for creative responses"""
        # Mix high and medium similarity cases
        high_sim = [c for c in similar_cases if c['similarity_score'] > 0.5]
        med_sim = [c for c in similar_cases if 0.2 < c['similarity_score'] <= 0.5]
        
        guidance = self.combine_diverse_patterns(high_sim + med_sim[:2])
        return await self.llm_generate(query, guidance)
```

## Domain-Specific Applications

### Customer Support Bot

```python
class SupportBot(MemoryBot):
    def __init__(self):
        super().__init__("support_bot")
        self.categories = ["technical", "billing", "general"]
    
    async def respond(self, user_message, category=None):
        # Classify if not provided
        if not category:
            category = await self.classify_message(user_message)
        
        # Retrieve category-specific cases
        state = State(
            query=user_message,
            tools=["knowledge_base", "ticket_system"],
            history=self.current_conversation,
            category=category
        )
        
        similar_cases = await self.storage.retrieve_similar_cases(
            f"{category}: {user_message}", k=5
        )
        
        return await self.generate_support_response(user_message, similar_cases)
    
    async def learn_from_resolution(self, interaction, resolved, resolution_time):
        """Learn from support ticket outcomes"""
        reward = self.calculate_support_reward(resolved, resolution_time)
        
        case = CaseTupleV1(
            state=interaction['state'],
            action=interaction['action'],
            reward=reward
        )
        
        await self.storage.add_case(case)
    
    def calculate_support_reward(self, resolved, resolution_time):
        """Reward based on resolution success and speed"""
        if not resolved:
            return 0.0
        
        # Faster resolution = higher reward
        if resolution_time < 5:  # minutes
            return 1.0
        elif resolution_time < 15:
            return 0.8
        elif resolution_time < 30:
            return 0.6
        else:
            return 0.4
```

### Educational Tutor Bot

```python
class TutorBot(MemoryBot):
    def __init__(self, subject="general"):
        super().__init__(f"tutor_{subject}")
        self.subject = subject
        self.difficulty_levels = ["beginner", "intermediate", "advanced"]
    
    async def respond(self, question, student_level="intermediate"):
        # Retrieve cases matching student level and subject
        cases = await self.storage.retrieve_similar_cases(
            f"{student_level} {self.subject}: {question}", k=4
        )
        
        # Filter for successful teaching cases
        successful_cases = [
            c for c in cases 
            if c['reward'] > 0.7 and c.get('student_understood', False)
        ]
        
        response = await self.generate_educational_response(
            question, successful_cases, student_level
        )
        
        return response
    
    async def learn_from_quiz_results(self, question, explanation, quiz_score):
        """Learn from student comprehension"""
        reward = quiz_score / 100.0  # Convert percentage to 0-1
        
        state = State(
            query=question,
            tools=["curriculum", "examples"],
            history=self.current_conversation,
            difficulty=self.estimate_difficulty(question)
        )
        
        action = {
            "explanation": explanation,
            "teaching_method": self.identify_method(explanation),
            "examples_used": self.count_examples(explanation)
        }
        
        case = CaseTupleV1(state=state, action=action, reward=reward)
        await self.storage.add_case(case)
```

## Performance Optimization

### Case Retrieval Optimization

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class OptimizedCaseStorage(CaseStorage):
    def __init__(self, storage_path="optimized_cases.pkl"):
        super().__init__(storage_path)
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.case_vectors = None
        self.needs_reindex = True
    
    async def add_case(self, case):
        await super().add_case(case)
        self.needs_reindex = True
    
    def reindex_cases(self):
        """Build vector index for fast similarity search"""
        if not self.cases:
            return
        
        queries = [case.state.query for case in self.cases]
        self.case_vectors = self.vectorizer.fit_transform(queries)
        self.needs_reindex = False
    
    async def retrieve_similar_cases(self, query, k=4):
        """Fast vector-based similarity search"""
        if self.needs_reindex:
            self.reindex_cases()
        
        if not self.cases:
            return []
        
        # Vectorize query
        query_vector = self.vectorizer.transform([query])
        
        # Calculate similarities
        similarities = cosine_similarity(query_vector, self.case_vectors)[0]
        
        # Get top k indices
        top_indices = np.argsort(similarities)[-k:][::-1]
        
        # Return formatted results
        results = []
        for idx in top_indices:
            case = self.cases[idx]
            results.append({
                'action': case.action,
                'reward': case.reward,
                'success': case.reward > 0.5,
                'similarity_score': similarities[idx],
                'query': case.state.query
            })
        
        return results
```

### Memory Management

```python
class ManagedCaseStorage(CaseStorage):
    def __init__(self, storage_path="managed_cases.pkl", max_cases=10000):
        super().__init__(storage_path, max_cases)
        self.cleanup_threshold = 0.9  # Cleanup when 90% full
    
    async def add_case(self, case):
        # Check if cleanup needed
        if len(self.cases) > self.max_cases * self.cleanup_threshold:
            await self.smart_cleanup()
        
        await super().add_case(case)
    
    async def smart_cleanup(self):
        """Remove low-value cases intelligently"""
        if len(self.cases) < 100:
            return
        
        # Sort by value (reward * recency * uniqueness)
        scored_cases = []
        for i, case in enumerate(self.cases):
            recency = i / len(self.cases)  # More recent = higher score
            uniqueness = self.calculate_uniqueness(case, i)
            value = case.reward * recency * uniqueness
            scored_cases.append((value, i, case))
        
        # Keep top 70%
        scored_cases.sort(reverse=True)
        keep_count = int(len(self.cases) * 0.7)
        self.cases = [case for _, _, case in scored_cases[:keep_count]]
        
        logger.info(f"Cleaned up cases: {len(scored_cases)} -> {len(self.cases)}")
    
    def calculate_uniqueness(self, target_case, target_index):
        """Calculate how unique this case is compared to others"""
        similarities = []
        for i, case in enumerate(self.cases):
            if i == target_index:
                continue
            sim = self.simple_similarity(target_case.state.query, case.state.query)
            similarities.append(sim)
        
        # High uniqueness = low average similarity
        return 1.0 - (sum(similarities) / len(similarities) if similarities else 0)
```

## Testing and Debugging

### Case Analysis Tools

```python
class CaseAnalyzer:
    def __init__(self, storage_path):
        self.storage = CaseStorage(storage_path)
    
    def analyze_performance(self):
        """Generate performance metrics"""
        if not self.storage.cases:
            return {"message": "No cases to analyze"}
        
        rewards = [case.reward for case in self.storage.cases]
        
        return {
            "total_cases": len(self.storage.cases),
            "average_reward": sum(rewards) / len(rewards),
            "success_rate": sum(1 for r in rewards if r > 0.5) / len(rewards),
            "reward_distribution": {
                "high (>0.8)": sum(1 for r in rewards if r > 0.8),
                "medium (0.3-0.8)": sum(1 for r in rewards if 0.3 <= r <= 0.8),
                "low (<0.3)": sum(1 for r in rewards if r < 0.3)
            }
        }
    
    def find_problematic_cases(self, threshold=0.3):
        """Identify cases with low rewards for analysis"""
        return [
            {
                "query": case.state.query,
                "reward": case.reward,
                "action": case.action
            }
            for case in self.storage.cases 
            if case.reward < threshold
        ]
    
    def export_cases_for_analysis(self, output_file):
        """Export cases to JSON for external analysis"""
        import json
        
        export_data = []
        for case in self.storage.cases:
            export_data.append({
                "query": case.state.query,
                "tools": case.state.tools,
                "action": case.action,
                "reward": case.reward,
                "schema_version": case.schema_version
            })
        
        with open(output_file, 'w') as f:
            json.dump(export_data, f, indent=2)
```

### Testing Framework

```python
import unittest
from unittest.mock import AsyncMock

class TestCaseMemoryBot(unittest.TestCase):
    def setUp(self):
        self.bot = MemoryBot("test_bot")
        self.test_cases = [
            ("Hello", "Hello! How can I help you?", 1.0),
            ("What's the weather?", "I can't check weather directly.", 0.6),
            ("Thank you", "You're welcome!", 1.0)
        ]
    
    async def test_learning_cycle(self):
        """Test complete learning cycle"""
        for query, expected_response, reward in self.test_cases:
            # Generate response
            response = await self.bot.respond(query)
            
            # Simulate user feedback
            await self.bot.learn_from_interaction(query, response, {"rating": reward * 5})
        
        # Verify cases were stored
        self.assertEqual(len(self.bot.storage.cases), len(self.test_cases))
    
    async def test_case_retrieval(self):
        """Test case retrieval accuracy"""
        # Add known cases
        for query, response, reward in self.test_cases:
            await self.bot.learn_from_interaction(query, response, {"rating": reward * 5})
        
        # Test retrieval
        similar = await self.bot.storage.retrieve_similar_cases("Hi there", k=2)
        
        # Should find "Hello" case
        self.assertTrue(any("Hello" in case['query'] for case in similar))
```

## Best Practices

### 1. State Design
- Include relevant context but avoid overly specific details
- Balance between specificity and generalizability
- Consider temporal factors (time of day, session length)

### 2. Reward Calculation
- Use multiple feedback signals when available
- Weight immediate vs. long-term feedback appropriately
- Consider uncertainty in reward estimation

### 3. Case Retrieval
- Start with conservative similarity thresholds
- Monitor and adjust based on performance
- Consider domain-specific similarity measures

### 4. Memory Management
- Implement intelligent cleanup strategies
- Monitor storage growth and performance
- Consider case archiving for long-term storage

### 5. Privacy and Security
- Anonymize sensitive information in cases
- Implement access controls for case storage
- Consider encryption for sensitive applications

This technical guide provides the foundation for implementing sophisticated case-based learning systems using the Memento framework. The memory system enables continuous improvement without traditional model training, making it ideal for adaptive chatbots and AI agents.