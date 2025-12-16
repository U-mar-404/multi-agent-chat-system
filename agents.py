import json
from planner import QueryPlanner, MEMORY_THRESHOLD

STOPWORDS = {"what", "is", "a", "the", "in", "on", "for", "and", "or", "to", "about", "me", "are", "an"}

def extract_subject(query):
    """Extract main subject from a query by removing stopwords."""
    tokens = [word.strip().lower() for word in query.lower().split() if word.strip() and word.lower() not in STOPWORDS]
    return tokens[-1] if tokens else query.lower().strip()


class Coordinator:
    def __init__(self, memory_agent=None):
        self.memory_agent = memory_agent or MemoryAgent()
        self.planner = QueryPlanner(memory_agent=self.memory_agent)
        self.research_agent = ResearchAgent()
        self.analysis_agent = AnalysisAgent()
        print("[COORDINATOR] Initialized with Research, Analysis, and Memory agents")
    
    def process_query(self, query, memory):
        print(f"[COORDINATOR] Received query: '{query}'")
        agent_plan = self.planner.plan(query, memory)
        print(f"[COORDINATOR] Plan: {agent_plan.get('reason', 'No reason provided')}")
        
        memory_context = agent_plan.get("memory_result") if agent_plan.get("memory_reuse") else None
        return self._execute_plan(query, agent_plan, memory_context)
    
    def _execute_plan(self, query, plan, memory_context):
        data = None
        
        if plan.get('needs_research'):
            print("[COORDINATOR] Deploying Research Agent...")
            data = self.research_agent.search(query)
        
        if plan.get('needs_analysis'):
            print("[COORDINATOR] Deploying Analysis Agent...")
            return self.analysis_agent.analyze(query, data, memory_context)
        
        if data:
            return f"Found information: {data}"
        
        return "I don't have enough information to answer that query."


class ResearchAgent:
    def __init__(self):
        self.knowledge_base = self._load_knowledge_base()
        print("[RESEARCH AGENT] Initialized with knowledge base")

    def _load_knowledge_base(self):
        try:
            with open('knowledge_base.json', 'r') as f:
                kb = json.load(f)
            
            # Normalize all text to lowercase for easier matching
            normalized_kb = {}
            for category, items in kb.items():
                normalized_items = []
                for item in items:
                    normalized_item = item.copy()
                    normalized_item['name'] = item.get('name', '').lower().strip()
                    normalized_item['description'] = item.get('description', '').lower()
                    normalized_item['features'] = [feat.lower() for feat in item.get('features', [])]
                    # Store original name for display
                    normalized_item['display_name'] = item.get('name', '')
                    normalized_items.append(normalized_item)
                normalized_kb[category] = normalized_items
            return normalized_kb
        except FileNotFoundError:
            print("[RESEARCH AGENT] KB not found, using empty KB")
            return {}

    def search(self, query):
        """Search for items matching the query subject"""
        subject = extract_subject(query).lower().strip()
        print(f"[RESEARCH AGENT] Searching for subject: '{subject}'")
        i=0
        matches = []
        for category, items in self.knowledge_base.items():
            for item in items:
                item_name = item.get('name', '').lower().strip()
                item_words = [w.strip() for w in item_name.split()]  # split KB name into words
                if i==0:
                    print(item_words)
                i+=1
                # 1. Exact match on the full name
                if item_name == subject:
                    print(f"[RESEARCH AGENT] Found exact match: '{item.get('display_name', item_name)}'")
                    matches.append(item)

                # 2. Check if the subject exists in any word of the KB name
                elif subject in item_words:
                    print(f"[RESEARCH AGENT] Found word-level match: '{item.get('display_name', item_name)}'")
                    matches.append(item)

                # 3. Partial match anywhere in the name
                elif subject in item_name:
                    print(f"[RESEARCH AGENT] Found partial match: '{item.get('display_name', item_name)}'")
                    matches.append(item)

        if not matches:
            print(f"[RESEARCH AGENT] No matches found for '{subject}'")

        return matches



class AnalysisAgent:
    def __init__(self):
        print("[ANALYSIS AGENT] Initialized")

    def analyze(self, query, data, memory_context):
        if not data:
            return "No information found."
        
        subject = extract_subject(query)
        # Look for exact matches first
        exact_matches = [item for item in data if item.get('name', '').lower().strip() == subject]
        
        if not exact_matches:
            # If no exact match, use the first available item
            if data:
                exact_matches = [data[0]]
            else:
                return "No information found."
        
        item = exact_matches[0]
        explanation = ""
        
        if memory_context:
            explanation += f"Based on previous discussion about '{memory_context['interaction']['query']}', "
        
        # Use display name if available, otherwise use the normalized name
        item_name = item.get('display_name', item['name'])
        explanation += f"{item_name}: {item['description']}"
        if item.get('features'):
            explanation += f"\nKey features: {', '.join(item['features'])}"
        
        return explanation


class MemoryAgent:
    def __init__(self):
        print("[MEMORY AGENT] Initialized")

    def search_memory(self, query, memory):
        relevant = memory.search_similar(query)
        if relevant and relevant.get('similarity', 0) >= MEMORY_THRESHOLD:
            return relevant
        return None