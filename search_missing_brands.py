#!/usr/bin/env python3
"""
Search for Missing Router Brands with 1/2 inch collets
Targets specific brands that were missing from initial research
"""

import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv
import time

load_dotenv()

class BrandResearcher:
    """Research specific brands for 1/2 inch collet routers"""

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
                    "content": "You are a product research specialist. Provide exhaustive lists with exact model numbers, current prices in GBP, and UK retailer availability."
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
            raise

    def search_brand(self, brand_name):
        """Search for specific brand routers with 1/2 inch collets"""
        prompt = f"""
        Research ALL {brand_name} woodworking routers with 1/2 inch (12.7mm) collets currently available in the UK (October 2025).

        For {brand_name} specifically:
        1. List EVERY model with 1/2" collet (including models that accept 1/2" via adapter)
        2. Include EXACT model numbers
        3. Provide CURRENT UK PRICES in GBP
        4. List ALL UK retailers selling each model (Screwfix, Toolstation, Amazon UK, Axminster, Toolstop, FFX, Machine Mart, B&Q, Wickes, etc.)
        5. Include specifications: Power (W/V), Speed (RPM), Weight, Type (Plunge/Fixed/Combo/Cordless)
        6. Note stock availability
        7. Provide direct product URLs where possible

        Search parameters:
        - "{brand_name} router 1/2 collet UK"
        - "{brand_name} router 12.7mm UK"
        - "{brand_name} plunge router half inch UK"
        - Include corded and cordless models
        - Include current models and recent models still in stock

        Format each router as:
        **{brand_name} [Model Number]**
        - Price Range: £XX - £XX (list retailers with prices)
        - Retailers: [List all UK retailers selling it]
        - Type: [Plunge/Fixed/Combo/Cordless]
        - Power: XXW or XXV
        - Speed: X,XXX-XX,XXX RPM
        - URLs: [List retailer links]

        If {brand_name} does NOT make any 1/2" collet routers, state that clearly.
        Be thorough - I need EVERY {brand_name} router with 1/2" collet capability.
        """

        print(f"\n{'='*80}")
        print(f"Researching: {brand_name}")
        print(f"{'='*80}")

        result = self.query(prompt)

        return {
            'brand': brand_name,
            'timestamp': datetime.now().isoformat(),
            'content': result["choices"][0]["message"]["content"],
            'citations': result.get("citations", []),
            'model_used': result.get("model", "unknown")
        }

    def search_all_missing_brands(self):
        """Search all brands that were missing from initial research"""

        # Complete list of router brands that may have 1/2" collet models
        brands = [
            # Premium/Professional (likely to have 1/2" models)
            "Festool",
            "Milwaukee",
            "Metabo",
            "Hitachi",
            "HiKOKI",  # Hitachi rebranded
            "Porter-Cable",
            "Ridgid",

            # Mid-range brands
            "Craftsman",
            "Black & Decker",
            "Katsu",
            "Scheppach",
            "VonHaus",
            "Lumberjack",
            "Clarke",
            "Draper",

            # Budget brands (less likely but worth checking)
            "Parkside",  # Lidl brand
            "Titan",  # Screwfix brand
            "Performance Power",  # B&Q brand
            "Mac Allister",  # B&Q brand

            # Other professional brands
            "Fein",
            "AEG",
            "JCB",
        ]

        print("\n" + "="*80)
        print("COMPREHENSIVE BRAND SEARCH - Missing 1/2 inch Collet Routers")
        print("="*80)
        print(f"Searching {len(brands)} brands for complete market coverage\n")

        for brand in brands:
            try:
                result = self.search_brand(brand)
                self.results.append(result)

                # Display summary
                print(f"✓ {brand} search complete")
                print(f"  Citations: {len(result['citations'])}")

                # Brief preview
                content_preview = result['content'][:200].replace('\n', ' ')
                print(f"  Preview: {content_preview}...")

                # Respectful delay
                time.sleep(3)

            except Exception as e:
                print(f"✗ Error searching {brand}: {e}")
                continue

        print("\n" + "="*80)
        print(f"BRAND SEARCH COMPLETE - {len(self.results)} brands researched")
        print("="*80)

    def save_results(self):
        """Save brand research results"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save JSON
        json_filename = f"brand_research_{timestamp}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'total_brands': len(self.results),
                'brands': self.results
            }, f, indent=2, ensure_ascii=False)
        print(f"\n✓ JSON saved to {json_filename}")

        # Save Markdown
        md_filename = f"brand_research_{timestamp}.md"
        with open(md_filename, 'w', encoding='utf-8') as f:
            f.write(f"# Complete Brand Research - 1/2\" Collet Routers\n\n")
            f.write(f"**Research Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**Brands Researched:** {len(self.results)}\n\n")
            f.write(f"## Table of Contents\n\n")

            for i, result in enumerate(self.results, 1):
                f.write(f"{i}. [{result['brand']}](#{result['brand'].lower().replace(' ', '-')})\n")

            f.write("\n---\n")

            for result in self.results:
                f.write(f"\n## {result['brand']}\n\n")
                f.write(f"**Researched:** {result['timestamp']}\n\n")
                f.write(f"### Models Found\n\n")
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
        researcher = BrandResearcher()

        # Search all missing brands
        researcher.search_all_missing_brands()

        # Save results
        if researcher.results:
            researcher.save_results()

            # Summary
            print("\n" + "="*80)
            print("BRAND RESEARCH SUMMARY")
            print("="*80)

            brands_with_models = 0
            brands_without_models = 0

            for result in researcher.results:
                has_models = "does not" not in result['content'].lower()[:500] or len(result['citations']) > 2
                if has_models:
                    brands_with_models += 1
                    print(f"✓ {result['brand']}: {len(result['citations'])} sources")
                else:
                    brands_without_models += 1
                    print(f"○ {result['brand']}: No 1/2\" models found")

            print(f"\nBrands with 1/2\" routers: {brands_with_models}")
            print(f"Brands without 1/2\" routers: {brands_without_models}")
        else:
            print("\n⚠ No results collected")

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
