"""
Query Planner - Determines which agents are needed for a given query
with Memory Agent integration
"""

MEMORY_THRESHOLD = 0.5  # Lowered threshold to enable memory reuse

class QueryPlanner:
    """
    Analyzes queries and creates execution plans
    """

    def __init__(self, memory_agent=None):
        self.memory_agent = memory_agent

        # Keywords that indicate specific needs
        self.research_keywords = [
            'what', 'who', 'where', 'when', 'find', 'search',
            'tell me', 'information', 'about'
        ]

        self.analysis_keywords = [
            'compare', 'analyze', 'best', 'recommend', 'difference',
            'explain', 'why', 'how', 'versus', 'vs', 'top'
        ]

        self.simple_keywords = [
            'hello', 'hi', 'thanks', 'thank you', 'bye'
        ]

    def plan(self, query, memory=None):
        """
        Create an execution plan based on query analysis and memory relevance
        """
        query_lower = query.lower()

        # Step 1: Check for simple greetings
        is_simple = any(keyword in query_lower for keyword in self.simple_keywords)
        if is_simple:
            return {
                'needs_research': False,
                'needs_analysis': False,
                'memory_reuse': False,
                'complexity': 'simple',
                'reason': 'Simple greeting or acknowledgment',
                'memory_result': None
            }

        # Step 2: Memory check
        memory_result = None
        memory_reuse = False
        if self.memory_agent and memory:
            memory_result = self.memory_agent.search_memory(query, memory)
            if memory_result and memory_result.get('similarity', 0) >= MEMORY_THRESHOLD:
                memory_reuse = True

        # Step 3: Determine if research is needed
        needs_research = any(keyword in query_lower for keyword in self.research_keywords)
        needs_analysis = any(keyword in query_lower for keyword in self.analysis_keywords)

        # Step 4: Assess complexity
        complexity = self._assess_complexity(query_lower)

        # Question mark implies research
        if '?' in query:
            needs_research = True

        # Default analysis if research triggered
        if needs_research and not needs_analysis:
            needs_analysis = True

        # Step 5: Build reason (memory enhances but doesn't replace research)
        if memory_reuse:
            reason = f"Memory match score: {memory_result['similarity']} (above threshold), will enhance with fresh research"
        else:
            reason = self._explain_plan(needs_research, needs_analysis, complexity)

        return {
            'needs_research': needs_research,
            'needs_analysis': needs_analysis,
            'memory_reuse': memory_reuse,
            'complexity': complexity,
            'reason': reason,
            'memory_result': memory_result
        }

    def _assess_complexity(self, query):
        word_count = len(query.split())
        has_comparison = any(word in query for word in ['compare', 'versus', 'vs', 'difference'])
        has_multiple_questions = query.count('?') > 1 or ' and ' in query

        if has_comparison or has_multiple_questions or word_count > 15:
            return 'complex'
        elif word_count > 7:
            return 'moderate'
        else:
            return 'simple'

    def _explain_plan(self, needs_research, needs_analysis, complexity):
        parts = []

        if needs_research:
            parts.append("research needed")
        if needs_analysis:
            parts.append("analysis required")

        parts.append(f"complexity: {complexity}")

        return ", ".join(parts)