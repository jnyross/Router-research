#!/usr/bin/env python3
"""
Router Research Tool using Perplexity AI
Researches woodworking routers with 1/2 inch collets available in the UK
"""

import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class PerplexityResearcher:
    """Handles research queries using Perplexity API"""

    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('PERPLEXITY_API_KEY')
        if not self.api_key:
            raise ValueError("Perplexity API key not found. Set PERPLEXITY_API_KEY in .env file")

        self.base_url = "https://api.perplexity.ai/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def query(self, prompt, model="sonar-pro"):
        """
        Send a query to Perplexity API

        Args:
            prompt: The research question
            model: Perplexity model to use (sonar, sonar-pro, sonar-reasoning)

        Returns:
            dict: API response with content and citations
        """
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a research assistant specializing in product research and price comparison. Provide detailed, accurate information with specific prices, model numbers, and retailer links."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2,  # Lower temperature for factual research
            "return_citations": True,
            "return_images": False
        }

        try:
            response = requests.post(self.base_url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error querying Perplexity API: {e}")
            if hasattr(e.response, 'text'):
                print(f"Response: {e.response.text}")
            raise

    def research_routers_comprehensive(self):
        """Comprehensive research of ALL UK routers with 1/2 inch collets"""
        prompt = """
        I need a COMPREHENSIVE and EXHAUSTIVE list of ALL woodworking routers with 1/2 inch (12.7mm) collets currently available for purchase in the UK as of October 2025.

        REQUIREMENTS:
        - List EVERY router model you can find, not just popular ones
        - Include ALL brands: DeWalt, Makita, Bosch, Trend, Triton, Festool, Milwaukee, Metabo, Ryobi, Silverline, Einhell, Erbauer, Hitachi, Black & Decker, Craftsman, Evolution, Katsu, etc.
        - Search ALL major UK retailers:
          * Screwfix
          * Toolstation
          * Amazon UK
          * Machine Mart
          * Axminster Tools
          * Toolstop
          * FFX
          * Tools4Trade
          * SGS Engineering
          * ITS (Industrial Tooling Supplies)
          * Powertool World
          * Tool Station
          * Homebase
          * B&Q
          * Wickes
          * Tooled-Up
          * MyToolShed

        For EACH router found, provide:
        1. Exact brand and full model number
        2. CURRENT LIVE PRICE in GBP (as of October 2025)
        3. EVERY retailer selling it with individual prices
        4. Stock availability status
        5. Key specs: Motor power (watts), speed range (RPM), weight (kg)
        6. Type: Plunge, Fixed Base, or Combo Kit
        7. Direct product URL for each retailer

        COVERAGE:
        - Include budget models (under £100)
        - Include mid-range (£100-£300)
        - Include professional/premium (£300+)
        - Include corded and cordless models
        - Include both 1/2" only and 1/4"+1/2" combo collet routers
        - Include discontinued models if still in stock somewhere
        - Include special offers, deals, or bundle kits

        FORMAT:
        Group by brand, then list all models. For each model, show all retailers with their individual prices.

        DO NOT limit to 10-15 routers. I need the COMPLETE UK market inventory of 1/2 inch collet routers.
        """

        print("Querying Perplexity AI for COMPREHENSIVE UK router research...")
        print("This may take longer as we're searching the entire UK market...")
        return self.query(prompt, model="sonar-pro")

    def format_results(self, response):
        """Format API response into structured data"""
        result = {
            "timestamp": datetime.now().isoformat(),
            "query_type": "UK Routers - 1/2 inch collet - COMPREHENSIVE",
            "model_used": response.get("model", "unknown"),
            "content": response["choices"][0]["message"]["content"],
            "citations": response.get("citations", [])
        }
        return result

    def save_results(self, data, base_filename="router_results"):
        """Save results in both JSON and Markdown formats"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save JSON
        json_filename = f"{base_filename}_{timestamp}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Results saved to {json_filename}")

        # Save Markdown
        md_filename = f"{base_filename}_{timestamp}.md"
        with open(md_filename, 'w', encoding='utf-8') as f:
            f.write(f"# Router Research Results\n\n")
            f.write(f"**Date:** {data['timestamp']}\n\n")
            f.write(f"**Query:** {data['query_type']}\n\n")
            f.write(f"**Model:** {data['model_used']}\n\n")
            f.write(f"## Research Findings\n\n")
            f.write(data['content'])
            f.write(f"\n\n## Sources\n\n")
            for i, citation in enumerate(data['citations'], 1):
                f.write(f"{i}. {citation}\n")
        print(f"Results saved to {md_filename}")

        return json_filename, md_filename


def main():
    """Main execution function"""
    try:
        # Initialize researcher
        researcher = PerplexityResearcher()

        # Perform comprehensive research
        response = researcher.research_routers_comprehensive()

        # Format results
        results = researcher.format_results(response)

        # Display results
        print("\n" + "="*80)
        print("RESEARCH RESULTS")
        print("="*80 + "\n")
        print(results['content'])
        print("\n" + "="*80)
        print(f"Sources: {len(results['citations'])} citations found")
        print("="*80 + "\n")

        # Save results
        json_file, md_file = researcher.save_results(results)

        print(f"\n✓ Research complete!")
        print(f"✓ View results in {md_file}")

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
