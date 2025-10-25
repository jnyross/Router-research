#!/usr/bin/env python3
"""
Research User Reviews for Top Routers using Perplexity API
Analyzes user reviews from Amazon UK, Screwfix, Toolstation, Axminster
"""

import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv
import time

load_dotenv()

class UserReviewResearcher:
    """Research and analyze user reviews for routers"""

    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('PERPLEXITY_API_KEY')
        if not self.api_key:
            raise ValueError("Perplexity API key not found")

        self.base_url = "https://api.perplexity.ai/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        self.results = []

    def query(self, prompt, model="sonar-pro"):
        """Send query to Perplexity API"""
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a user review analysis specialist. Extract authentic user experiences, recurring themes, and sentiment from product reviews."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2,
            "return_citations": True,
            "return_images": False
        }

        try:
            response = requests.post(self.base_url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error: {e}")
            raise

    def research_router_reviews(self, brand, model):
        """Research user reviews for a specific router"""
        prompt = f"""
        Analyze user reviews for the {brand} {model} woodworking router from UK retailers (October 2025).

        Search for reviews on:
        - Amazon UK
        - Screwfix
        - Toolstation
        - Axminster Tools
        - Other UK retailers with customer reviews

        For this router, provide:

        **USER SATISFACTION SUMMARY:**
        - Overall sentiment (Very Positive / Positive / Mixed / Negative / Very Negative)
        - Review volume (High / Medium / Low / None)
        - Average star rating if available
        - Common use cases mentioned by users

        **TOP 3 PRAISES** (Most frequently mentioned positives):
        1. [What users love - with frequency indication if possible]
        2. [Second most praised aspect]
        3. [Third most praised aspect]

        **TOP 3 COMPLAINTS** (Most frequently mentioned negatives):
        1. [Most common complaint or issue]
        2. [Second most common complaint]
        3. [Third most common complaint]

        **RECURRING THEMES:**
        - Build quality and durability observations
        - Ease of use and ergonomics feedback
        - Performance and power adequacy
        - Value for money assessment
        - Comparison to competitors (if mentioned)

        **COMMON ISSUES / FAILURE MODES:**
        - Any reported failures or defects
        - Wear patterns or parts that fail early
        - Quality control issues
        - Safety concerns

        **REAL-WORLD USE CASES:**
        - Router table use feedback
        - Handheld use feedback
        - Heavy-duty use feedback
        - Fine detail work feedback

        **USER SATISFACTION SCORE:** [0-100 based on overall sentiment and review patterns]

        **RELIABILITY INDICATORS:**
        - Long-term ownership reports
        - Warranty claims mentioned
        - Would users buy again?

        Focus on AUTHENTIC USER EXPERIENCES, not marketing claims. Extract patterns from multiple reviews.
        If reviews are limited or unavailable for this specific model, clearly state that.
        """

        print(f"\n{'='*80}")
        print(f"Researching User Reviews: {brand} {model}")
        print(f"{'='*80}")

        result = self.query(prompt)

        return {
            'brand': brand,
            'model': model,
            'timestamp': datetime.now().isoformat(),
            'content': result["choices"][0]["message"]["content"],
            'citations': result.get("citations", []),
            'model_used': result.get("model", "unknown")
        }

    def research_top_routers(self):
        """Research user reviews for top recommended routers"""

        # Top routers based on recommendations and price tiers
        routers_to_research = [
            # Top recommendations (Priority 1)
            ("DeWalt", "DW625EK"),           # £300 - Current top recommendation
            ("Makita", "RP2301FCX"),         # £350 - Heavy-duty champion
            ("Triton", "TRA001"),            # £249 - Best value pro
            ("HiKOKI", "M12VE"),             # £164 - Best value overall

            # Budget tier (Priority 2)
            ("Erbauer", "ERB380ROU"),        # £100 - Budget option
            ("Triton", "MOF001"),            # £120 - Budget alternative

            # Professional tier (Priority 3)
            ("Festool", "OF 1400 EQ-Plus"),  # £550 - Premium dust extraction
            ("Trend", "T11EK"),              # £329 - Professional workhorse
            ("Bosch", "GOF 2000 CE"),        # £280 - Professional quality

            # Premium tier (Priority 4)
            ("Festool", "OF 2200 EB-Plus"),  # £700+ - Top premium

            # Cordless options (Priority 5)
            ("Milwaukee", "M18FR12KIT-0P"),  # £408 - Cordless premium
        ]

        print("\n" + "="*80)
        print("USER REVIEW RESEARCH - TOP UK ROUTERS")
        print("="*80)
        print(f"Researching {len(routers_to_research)} router models\n")

        for brand, model in routers_to_research:
            try:
                result = self.research_router_reviews(brand, model)
                self.results.append(result)

                # Display summary
                print(f"✓ {brand} {model} review research complete")
                print(f"  Citations: {len(result['citations'])}")

                # Brief preview
                content_preview = result['content'][:200].replace('\n', ' ')
                print(f"  Preview: {content_preview}...")

                # Respectful delay (Perplexity rate limits)
                time.sleep(3)

            except Exception as e:
                print(f"✗ Error researching {brand} {model}: {e}")
                continue

        print("\n" + "="*80)
        print(f"REVIEW RESEARCH COMPLETE - {len(self.results)} routers analyzed")
        print("="*80)

    def save_results(self):
        """Save review research results"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save JSON
        json_filename = f"user_review_research_{timestamp}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'total_routers': len(self.results),
                'review_analyses': self.results
            }, f, indent=2, ensure_ascii=False)
        print(f"\n✓ JSON saved to {json_filename}")

        # Save Markdown
        md_filename = f"user_review_research_{timestamp}.md"
        with open(md_filename, 'w', encoding='utf-8') as f:
            f.write(f"# User Review Research - UK Router Market\n\n")
            f.write(f"**Research Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**Routers Analyzed:** {len(self.results)}\n\n")
            f.write(f"**Research Method:** Perplexity API analysis of UK retailer reviews\n\n")
            f.write(f"**Sources:** Amazon UK, Screwfix, Toolstation, Axminster Tools\n\n")

            f.write(f"## Table of Contents\n\n")
            for i, result in enumerate(self.results, 1):
                anchor = f"{result['brand']}-{result['model']}".lower().replace(' ', '-').replace('/', '')
                f.write(f"{i}. [{result['brand']} {result['model']}](#{anchor})\n")

            f.write("\n---\n")

            for result in self.results:
                anchor_name = f"{result['brand']} {result['model']}"
                f.write(f"\n## {anchor_name}\n\n")
                f.write(f"**Analyzed:** {result['timestamp']}\n\n")
                f.write(f"### User Review Analysis\n\n")
                f.write(result['content'])
                f.write(f"\n\n### Review Sources ({len(result['citations'])})\n\n")
                for i, citation in enumerate(result['citations'], 1):
                    f.write(f"{i}. {citation}\n")
                f.write("\n---\n")

        print(f"✓ Markdown saved to {md_filename}")

        return json_filename, md_filename


def main():
    """Main execution"""
    try:
        researcher = UserReviewResearcher()

        # Research all top routers
        researcher.research_top_routers()

        # Save results
        if researcher.results:
            researcher.save_results()

            # Summary
            print("\n" + "="*80)
            print("REVIEW RESEARCH SUMMARY")
            print("="*80)

            for result in researcher.results:
                # Extract satisfaction indicator from content
                content = result['content'].lower()
                if "very positive" in content:
                    sentiment = "😊 Very Positive"
                elif "positive" in content:
                    sentiment = "🙂 Positive"
                elif "mixed" in content:
                    sentiment = "😐 Mixed"
                elif "negative" in content:
                    sentiment = "☹️ Negative"
                else:
                    sentiment = "❓ Analysis Complete"

                print(f"{sentiment} {result['brand']} {result['model']} ({len(result['citations'])} sources)")

            print(f"\nTotal routers analyzed: {len(researcher.results)}")
        else:
            print("\n⚠ No results collected")

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
