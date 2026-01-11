import json
from duckduckgo_search import DDGS
from app.services.llm_inference import llm_service

class ResearchService:
    def fetch_profile(self, query: str) -> dict:
        """
        Uses DuckDuckGo Search to find profile data and uses LLM to parse it into a dictionary.
        """
        print(f"Researching prospect via DuckDuckGo: {query}")
        
        # 1. Perform Search (Open Source / Free)
        search_results = []
        try:
            # Extract slug/name from URL for better search
            # e.g. https://www.linkedin.com/in/justinalexia -> justinalexia
            query_term = query
            slug = ""
            if "linkedin.com/in/" in query:
                slug = query.split("linkedin.com/in/")[-1].split("/")[0]
                query_term = f"{slug} linkedin"

            print(f"Refined Search Query: {query_term}")

            with DDGS() as ddgs:
                # Broader search: Slug + LinkedIn, or full query
                # Removed strict 'site:' as it can be flaky via API/Scraper
                search_query = f'"{slug}" linkedin' if 'slug' in locals() else f"{query} linkedin"
                print(f"Executing DDG Search: {search_query}")
                
                results = list(ddgs.text(search_query, max_results=5))
                
                if not results and 'slug' in locals():
                     # Fallback 1: Slug only
                     print("Trying fallback search (slug)...")
                     results = list(ddgs.text(f"{slug}", max_results=3))

                # Fallback 2: Infer name from slug (e.g. justinalexia -> Justin Alexia)
                if not results and 'slug' in locals():
                     # Simple heuristic: if no hyphens, just use it. If hyphens, replace with space.
                     # Attempt to split camelCase or merged text? generic 'justinalexia' is hard.
                     # Let's try searching the slug with spaces if it looks like a merged name.
                     # Or just trust the search engine to handle 'justinalexia'.
                     pass

                valid_results = 0
                for r in results:
                    # Filter out obvious garbage/login pages
                    title_lower = r['title'].lower()
                    if any(x in title_lower for x in ['sign in', 'login', 'microsoft support', 'google account', 'yahoo', 'forgot password', 'baidu', 'wiki', 'encyclopedia']):
                        continue
                        
                    print(f"  - Found (Valid): {r['title']}")
                    search_results.append(f"Title: {r['title']}\nSnippet: {r['body']}\nLink: {r['href']}")
                    valid_results += 1
                
                if not valid_results and 'slug' in locals():
                     # Fallback 3: Separate slug (justinalexia -> justin alexia) and search
                     import re
                     # Split by capital letters if camelCase, or just try splitting by likely common names? 
                     # Simplest: Just use the slug string as is, maybe the search engine handles it.
                     # But let's try to be smart: if it's all lowercase, we can't easily split.
                     # We'll just search it as a non-quoted string.
                     print("Trying fallback search (spaced slug)...")
                     spaced_slug = slug.replace("-", " ")
                     results = list(ddgs.text(f"{spaced_slug} linkedin", max_results=3))
                     for r in results:
                        title_lower = r['title'].lower()
                        if any(x in title_lower for x in ['sign in', 'login', 'microsoft support', 'google account', 'yahoo', 'forgot password', 'baidu', 'wiki', 'encyclopedia']):
                            continue
                        print(f"  - Found (Valid-Fallback): {r['title']}")
                        search_results.append(f"Title: {r['title']}\nSnippet: {r['body']}\nLink: {r['href']}")
                        valid_results += 1
                
                if valid_results == 0:
                     print("No valid results found. Using inferred name.")
                     # We will still return a profile, but with minimal info
                     return {
                        "full_name": slug.title().replace("-", " "), # Best effort name
                        "occupation": "Professional", # Generic
                        "headline": "LinkedIn Member",
                        "summary": "Profile not publicly indexed.",
                        "articles": []
                     }

        except Exception as e:
            print(f"DuckDuckGo Search failed: {e}")
            return self._empty_profile()

        if not search_results:
            return self._empty_profile()

        research_context = "\n\n".join(search_results)
        print(f"Found {len(search_results)} search results. Analyzing with LLM...")

        # 2. Extract Structured Data using the LLM (Inference on search results)
        try:
            parsing_prompt = (
                f"Based on the following search results about a person, extract the structured data in JSON format.\n"
                f"Search Context:\n{research_context}\n\n"
                "Required JSON Structure:\n"
                "{\n"
                '  "full_name": "string",\n'
                '  "occupation": "string",\n'
                '  "headline": "string",\n'
                '  "summary": "string (summarize their background)",\n'
                '  "experiences": [{"company": "string", "title": "string"}],\n'
                '  "articles": [{"title": "string", "link": "string"}]\n'
                "}\n"
                "If exact details are missing, infer reasonable values from the snippets. Return ONLY valid JSON."
            )
            
            # Using generate_email for generic inference as it's just a text-to-text call
            structured_text = llm_service.generate_email(parsing_prompt) 
            
            # Clean markdown code blocks if present
            cleaned_json = structured_text.replace("```json", "").replace("```", "").strip()
            
            # Attempt to locate the JSON object if there's extra text
            start_idx = cleaned_json.find("{")
            end_idx = cleaned_json.rfind("}") + 1
            if start_idx != -1 and end_idx != -1:
                cleaned_json = cleaned_json[start_idx:end_idx]

            data = json.loads(cleaned_json)
            
            # Fallback for name if LLM failed or returned garbage (e.g. Logitech, Chinese chars)
            extracted_name = data.get("full_name", "Unknown")
            is_suspicious = False
            
            if extracted_name is None:
                extracted_name = "Unknown"
                is_suspicious = True
            
            # Check for Chinese characters
            if any(u'\u4e00' <= c <= u'\u9fff' for c in extracted_name):
                is_suspicious = True
            
            # Check for known corporate names that appear in bad search results
            if any(x in extracted_name.lower() for x in ['logitech', 'microsoft', 'google', 'unknown', 'overfitting', 'none', 'youtube', 'kakao', 'facebook']):
                is_suspicious = True

            print(f"Extracted Name: {extracted_name} (Suspicious: {is_suspicious})")

            if (is_suspicious or extracted_name == "Unknown") and slug:
                extracted_name = slug.title().replace("-", " ")

            # Ensure keys exist
            return {
                "full_name": extracted_name,
                "occupation": data.get("occupation", "Unknown"),
                "headline": data.get("headline", "Professional"),
                "summary": data.get("summary", "No summary available."),
                "experiences": data.get("experiences", []),
                "articles": data.get("articles", [])
            }
            
        except Exception as e:
            print(f"Error parsing research data: {e}")
            # Fallback
            fallback_name = "Prospect"
            if 'slug' in locals():
                fallback_name = slug.title().replace("-", " ")
                
            return {
                "full_name": fallback_name,
                "occupation": "Professional",
                "headline": "Professional",
                "summary": f"Found info but failed to parse: {research_context[:200]}...",
                "experiences": [],
                "articles": []
            }

    def _empty_profile(self):
        return {
            "full_name": "Unknown",
            "occupation": "Unknown",
            "headline": "Unknown",
            "summary": "Could not find information.",
            "experiences": [],
            "articles": []
        }

research_service = ResearchService()
