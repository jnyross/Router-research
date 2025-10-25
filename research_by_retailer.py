#!/usr/bin/env python3
"""
Retailer-Specific Router Research using Perplexity AI
Queries each major UK retailer individually for comprehensive coverage
"""

import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv
import time

# Load environment variables
load_dotenv()

class RetailerResearcher:
    """Research routers by querying each retailer individually"""

    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('PERPLEXITY_API_KEY')
        if not self.api_key:
            raise ValueError("Perplexity API key not found")

        self.base_url = "https://api.perplexity.ai/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        self.all_results = []

    def query(self, prompt, model="sonar-pro"):
        """Send query to Perplexity API"""
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a product research specialist. Provide exhaustive lists with exact model numbers, current prices in GBP, and direct product URLs. Be thorough and include every product you can find."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.1,
            "return_citations": True,
            "return_images": False
        }

        try:
            response = requests.post(self.base_url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error: {e}")
            if hasattr(e.response, 'text'):
                print(f"Response: {e.response.text}")
            raise

    def research_retailer(self, retailer_name, retailer_url):
        """Research a specific retailer for routers with 1/2 inch collets"""
        prompt = f"""
        Search {retailer_name} ({retailer_url}) for ALL woodworking routers with 1/2 inch (12.7mm) collets currently available in October 2025.

        Requirements:
        1. List EVERY router model with 1/2" collet available on {retailer_name}
        2. Include exact model numbers (e.g., DeWalt DW625EK, Makita RP2301FCX)
        3. Provide CURRENT LIVE PRICE in GBP for each model
        4. Include direct product URL for each router
        5. Note if item is in stock, low stock, or out of stock
        6. Include key specs: power (W), speed range (RPM), type (plunge/fixed/combo)

        Search parameters:
        - Search for "router 1/2 collet"
        - Search for "router 12.7mm collet"
        - Search for "plunge router half inch"
        - Include corded and cordless models
        - Include combo kits and individual units
        - Include budget, mid-range, and professional models

        Format each router as:
        **[Brand] [Model]**
        - Price: £XX.XX
        - Stock: [Status]
        - Type: [Plunge/Fixed/Combo]
        - Power: XXW / Voltage
        - Speed: X,XXX-XX,XXX RPM
        - URL: [direct link]

        Be exhaustive - I need EVERY 1/2" collet router {retailer_name} currently sells.
        """

        print(f"\n{'='*80}")
        print(f"Researching: {retailer_name}")
        print(f"{'='*80}")

        result = self.query(prompt)

        return {
            'retailer': retailer_name,
            'url': retailer_url,
            'timestamp': datetime.now().isoformat(),
            'content': result["choices"][0]["message"]["content"],
            'citations': result.get("citations", []),
            'model_used': result.get("model", "unknown")
        }

    def research_all_retailers(self):
        """Research all major UK retailers"""

        retailers = [
            ("Screwfix", "https://www.screwfix.com"),
            ("Toolstation", "https://www.toolstation.com"),
            ("Amazon UK", "https://www.amazon.co.uk"),
            ("Axminster Tools", "https://www.axminstertools.com"),
            ("Toolstop", "https://www.toolstop.co.uk"),
            ("Machine Mart", "https://www.machinemart.co.uk"),
            ("FFX", "https://www.ffx.co.uk"),
            ("B&Q", "https://www.diy.com"),
            ("Wickes", "https://www.wickes.co.uk"),
            ("Tooled-Up", "https://www.tooledup.com"),
        ]

        print("\n" + "="*80)
        print("COMPREHENSIVE RETAILER-BY-RETAILER RESEARCH")
        print("Researching 1/2 inch collet routers across all major UK retailers")
        print("="*80)

        for retailer_name, retailer_url in retailers:
            try:
                result = self.research_retailer(retailer_name, retailer_url)
                self.all_results.append(result)

                # Display abbreviated results
                print(f"\n✓ {retailer_name} research complete")
                print(f"  Citations: {len(result['citations'])}")

                # Respectful delay between requests
                time.sleep(3)

            except Exception as e:
                print(f"\n✗ Error researching {retailer_name}: {e}")
                continue

        print("\n" + "="*80)
        print(f"RESEARCH COMPLETE - {len(self.all_results)} retailers researched")
        print("="*80)

    def save_results(self):
        """Save all results"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save JSON
        json_filename = f"retailer_research_{timestamp}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'total_retailers': len(self.all_results),
                'retailers': self.all_results
            }, f, indent=2, ensure_ascii=False)
        print(f"\n✓ JSON saved to {json_filename}")

        # Save Markdown
        md_filename = f"retailer_research_{timestamp}.md"
        with open(md_filename, 'w', encoding='utf-8') as f:
            f.write(f"# Comprehensive UK Router Research by Retailer\n\n")
            f.write(f"**Research Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**Retailers Researched:** {len(self.all_results)}\n\n")
            f.write(f"## Table of Contents\n\n")

            for i, result in enumerate(self.all_results, 1):
                f.write(f"{i}. [{result['retailer']}](#{result['retailer'].lower().replace(' ', '-')})\n")

            f.write("\n---\n")

            for result in self.all_results:
                f.write(f"\n## {result['retailer']}\n\n")
                f.write(f"**Website:** {result['url']}\n\n")
                f.write(f"**Researched:** {result['timestamp']}\n\n")
                f.write(f"### Products Found\n\n")
                f.write(result['content'])
                f.write(f"\n\n### Sources\n\n")
                for i, citation in enumerate(result['citations'], 1):
                    f.write(f"{i}. {citation}\n")
                f.write("\n---\n")

        print(f"✓ Markdown saved to {md_filename}")

        return json_filename, md_filename


def main():
    """Main execution"""
    try:
        researcher = RetailerResearcher()

        # Research all retailers
        researcher.research_all_retailers()

        # Save results
        if researcher.all_results:
            researcher.save_results()

            # Summary
            print("\n" + "="*80)
            print("RESEARCH SUMMARY")
            print("="*80)
            for result in researcher.all_results:
                print(f"✓ {result['retailer']}: {len(result['citations'])} sources")
        else:
            print("\n⚠ No results collected")

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
