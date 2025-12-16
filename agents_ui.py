"""
Multi-Agent System - Agent Classes (UI Version)
Contains Coordinator, ResearchAgent, AnalysisAgent, and MemoryAgent
Modified to use UI Logger for Streamlit interface
"""

import json
from planner import QueryPlanner, MEMORY_THRESHOLD

STOPWORDS = {"what", "is", "are", "was", "were", "the", "a", "an", "and", "or", "to", "of", "in", "on", "for", "with", "okay", "ok", "tell", "me", "about"}


def extract_subject(query):
    """Extract all subject words from a query by removing stopwords."""
    tokens = [word.strip().lower() for word in query.lower().split() if word.strip() and word.lower() not in STOPWORDS]
    return tokens


class Coordinator:
    """
    Coordinator Agent - Routes queries to appropriate agents and orchestrates responses
    """

    def __init__(self, logger, memory_agent=None):
        self.logger = logger
        self.memory_agent = memory_agent or MemoryAgent(logger)
        self.planner = QueryPlanner(memory_agent=self.memory_agent)
        self.research_agent = ResearchAgent(logger)
        self.analysis_agent = AnalysisAgent(logger)
        self.logger.log("COORDINATOR", "Initialized with Research, Analysis, and Memory agents")

    def process_query(self, query, memory):
        """
        Main processing method - coordinates all agents
        """
        self.logger.log("COORDINATOR", f"Received query: '{query}'")

        # Step 1: Plan which agents are needed (includes memory check)
        self.logger.log("COORDINATOR", "Planning agent deployment with memory check...")
        agent_plan = self.planner.plan(query, memory)
        self.logger.log("COORDINATOR", f"Plan: {agent_plan['reason']}")

        memory_context = agent_plan.get("memory_result") if agent_plan.get("memory_reuse") else None

        # Step 2: Execute plan
        result = self._execute_plan(query, agent_plan, memory_context)
        return result

    def _execute_plan(self, query, plan, memory_context):
        """
        Execute the agent plan
        """
        data = None
        analysis = None

        # Research phase
        if plan['needs_research']:
            self.logger.log("COORDINATOR", "Deploying Research Agent...")
            data = self.research_agent.search(query)

        # Analysis phase
        if plan['needs_analysis']:
            self.logger.log("COORDINATOR", "Deploying Analysis Agent...")
            analysis = self.analysis_agent.analyze(query, data, memory_context)
            return analysis

        # If only research ran (no analysis needed)
        if data and not plan['needs_analysis']:
            return f"Found information: {data}"

        return "I don't have enough information to answer that query."


class ResearchAgent:
    """
    Research Agent - Retrieves information from knowledge base
    """

    def __init__(self, logger):
        self.logger = logger
        self.knowledge_base = self._load_knowledge_base()
        self.logger.log("RESEARCH AGENT", "Initialized with knowledge base")

    def _load_knowledge_base(self):
        """Load knowledge base from JSON file"""
        try:
            with open('knowledge_base.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            self.logger.log("RESEARCH AGENT", "Warning: knowledge_base.json not found, using empty KB")
            return {}

    def search(self, query):
        """
        Search knowledge base for relevant information - strict priority matching.
        Extracts all subject words from the query and checks them individually.
        """
        query_lower = query.lower().strip()
        subject_words = extract_subject(query)  # Returns all non-stopword tokens
        self.logger.log("RESEARCH AGENT", f"Searching for: '{query}' (extracted subject words: {subject_words})")

        results = []
        added_items = set()  # Track what we've already added to avoid duplicates

        for category, items in self.knowledge_base.items():
            for item in items:
                item_name_lower = item.get('name', '').lower().strip()
                item_words = item_name_lower.split()
                item_keywords = [kw.lower().strip() for kw in item.get('keywords', [])]
                item_id = f"{category}:{item_name_lower}"

                # Skip if already added
                if item_id in added_items:
                    continue

                # Priority 1: Exact match with full item name
                if item_name_lower in query_lower:
                    self.logger.log("RESEARCH AGENT", f"✓ Full name match: '{item.get('name')}'")
                    results.append(item)
                    added_items.add(item_id)
                    continue

                # Priority 2: Keyword match
                if any(word in item_keywords for word in subject_words):
                    matched_kw = [word for word in subject_words if word in item_keywords]
                    self.logger.log("RESEARCH AGENT", f"✓ Keyword match: '{item.get('name')}' (keywords: {matched_kw})")
                    results.append(item)
                    added_items.add(item_id)
                    continue

                # Priority 3: Word-level match - any subject word in item name
                if any(word in item_words for word in subject_words):
                    matched_words = [word for word in subject_words if word in item_words]
                    self.logger.log("RESEARCH AGENT", f"✓ Word-level match: '{item.get('name')}' (matched words: {matched_words})")
                    results.append(item)
                    added_items.add(item_id)
                    continue

                # Priority 4: Partial match - subject words as substring anywhere in item name
                if any(word in item_name_lower for word in subject_words):
                    matched_substr = [word for word in subject_words if word in item_name_lower]
                    self.logger.log("RESEARCH AGENT", f"✓ Partial match: '{item.get('name')}' (matched substrings: {matched_substr})")
                    results.append(item)
                    added_items.add(item_id)
                    continue

        if results:
            self.logger.log("RESEARCH AGENT", f"Found {len(results)} relevant item(s)")
        else:
            self.logger.log("RESEARCH AGENT", f"No matches found for '{subject_words}'")

        return results

class AnalysisAgent:
    """
    Analysis Agent - Processes and synthesizes information
    """

    def __init__(self, logger):
        self.logger = logger
        self.logger.log("ANALYSIS AGENT", "Initialized")

    def analyze(self, query, data, memory_context):
        """
        Analyze data and produce insights
        """
        self.logger.log("ANALYSIS AGENT", f"Analyzing data for query: '{query}'")

        # If no fresh data available
        if not data:
            self.logger.log("ANALYSIS AGENT", "No data to analyze")
            return "No information found in the knowledge base."

        query_lower = query.lower()
        if any(word in query_lower for word in ['compare', 'difference', 'versus', 'vs']):
            return self._comparative_analysis(data, query)
        elif any(word in query_lower for word in ['best', 'top', 'recommend']):
            return self._recommendation_analysis(data, query)
        elif any(word in query_lower for word in ['explain', 'what is', 'tell me about']):
            return self._explanatory_analysis(data, query, memory_context)
        else:
            return self._general_analysis(data, query)

    def _comparative_analysis(self, data, query):
        self.logger.log("ANALYSIS AGENT", "Performing comparative analysis")
        if len(data) < 2:
            return "Not enough items to compare."

        comparison = "**Comparison Analysis:**\n\n"
        for i, item in enumerate(data[:3], 1):
            name = item.get('name', 'Unknown')
            description = item.get('description', 'No description')
            rating = item.get('rating', 'N/A')
            comparison += f"**{i}. {name}** (Rating: {rating})\n"
            comparison += f"   - {description}\n"
            if 'features' in item:
                comparison += f"   - Key features: {', '.join(item['features'][:3])}\n"
            comparison += "\n"
        return comparison.strip()

    def _recommendation_analysis(self, data, query):
        self.logger.log("ANALYSIS AGENT", "Generating recommendations")
        if not data:
            return "No recommendations available."

        sorted_data = sorted(data, key=lambda x: x.get('rating', 0), reverse=True)
        recommendation = "**Top Recommendations:**\n\n"
        for i, item in enumerate(sorted_data[:3], 1):
            name = item.get('name', 'Unknown')
            rating = item.get('rating', 'N/A')
            description = item.get('description', 'No description')
            recommendation += f"**{i}. {name}** ⭐ {rating}/10\n"
            recommendation += f"   {description}\n\n"
        return recommendation.strip()

    def _explanatory_analysis(self, data, query, memory_context):
        self.logger.log("ANALYSIS AGENT", "Generating explanation")
        explanation = ""
        if memory_context:
            explanation += f"*Based on previous discussion about '{memory_context['interaction']['query']}'*\n\n"
        if data:
            first_item = data[0]
            name = first_item.get('name', 'Unknown')
            description = first_item.get('description', 'No description available')
            rating = first_item.get('rating', 'N/A')
            explanation += f"**{name}** (Rating: {rating}/10)\n\n{description}\n\n"
            if 'features' in first_item:
                explanation += "**Key Features:**\n"
                for feature in first_item['features']:
                    explanation += f"- {feature}\n"
        else:
            explanation = "No information found to explain."
        return explanation

    def _general_analysis(self, data, query):
        self.logger.log("ANALYSIS AGENT", "Performing general analysis")
        summary = f"**Found {len(data)} relevant items:**\n\n"
        for i, item in enumerate(data[:5], 1):
            name = item.get('name', 'Unknown')
            description = item.get('description', 'No description')
            truncated_desc = description[:100] + ('...' if len(description) > 100 else '')
            summary += f"**{i}. {name}**\n   {truncated_desc}\n\n"
        return summary.strip()


class MemoryAgent:
    """
    Memory Agent - Manages memory search and retrieval with relevance threshold
    """

    def __init__(self, logger):
        self.logger = logger
        self.logger.log("MEMORY AGENT", "Initialized")

    def search_memory(self, query, memory):
        """
        Search memory for relevant past interactions
        """
        self.logger.log("MEMORY AGENT", f"Searching memory for: '{query}'")
        relevant = memory.search_similar(query)

        if relevant:
            self.logger.log("MEMORY AGENT", f"Memory match score: {relevant['similarity']}")
            if relevant['similarity'] >= MEMORY_THRESHOLD:
                self.logger.log("MEMORY AGENT", "Memory is relevant, reusing it")
                return relevant
            else:
                self.logger.log("MEMORY AGENT", "Memory below threshold, ignoring")
        else:
            self.logger.log("MEMORY AGENT", "No relevant memory found")

        return None