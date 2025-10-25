#!/usr/bin/env python3
"""
Research Critical Missing Specifications using Perplexity API
Fills gaps identified by expert AI: dust ports, collets, warranties, safety features
"""

import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv
import time

load_dotenv()

class MissingSpecsResearcher:
    """Research missing critical specifications for routers"""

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
                    "content": "You are a technical specification extraction specialist. Provide exact specifications from official sources."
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

    def research_missing_specs(self, brand, model):
        """Research missing critical specifications for a specific router"""
        prompt = f"""
        Research the following CRITICAL SPECIFICATIONS for the {brand} {model} woodworking router available in the UK (October 2025).

        These specifications are often missing from basic product listings but are important for buyers:

        **DUST EXTRACTION:**
        - Dust port diameter (mm)
        - Dust port type (standard hose connection, proprietary, built-in dust shroud)
        - Dust extraction effectiveness (if mentioned in reviews/specs)

        **POWER CORD:**
        - Power cord length (meters)
        - Cord storage or management features

        **COLLETS INCLUDED:**
        - Which collet sizes are included in the box?
        - 1/4" (6.35mm) - Yes/No
        - 8mm - Yes/No
        - 1/2" (12.7mm) - Yes/No
        - Other sizes included
        - Optional collets available separately

        **SAFETY & ELECTRONIC FEATURES:**
        - Soft start: Yes/No
        - Constant speed electronics (maintains RPM under load): Yes/No
        - Electronic brake: Yes/No
        - LED work light: Yes/No
        - NVR switch (No Volt Release / restart protection): Yes/No
        - Spindle lock for easy bit changes: Yes/No

        **WARRANTY & SUPPORT:**
        - Manufacturer warranty length (years)
        - Extended warranty options available in UK
        - UK service center availability
        - Spare parts availability assessment

        **WEIGHT DETAILS:**
        - Net weight (router only, kg)
        - Packaged weight (with case/accessories, kg)
        - Weight distribution and balance (if mentioned)

        **ROUTER TABLE FEATURES:**
        - Above-table height adjustment: Yes/No
        - Above-table bit change capability: Yes/No
        - Router plate compatibility (standard hole patterns)
        - Base opening diameter (mm)

        **ACCESSORIES INCLUDED:**
        - Carrying case: Yes/No (type)
        - Guide bushings/template guides: Yes/No (how many)
        - Edge guide: Yes/No
        - Dust extraction adapters: Yes/No
        - Wrenches and tools: Yes/No

        **ADDITIONAL PRACTICAL SPECS:**
        - Maximum bit diameter recommended (mm)
        - Plunge action smoothness (if mentioned in professional reviews)
        - Noise level (dB) if available
        - Vibration level (m/s²) if available

        Sources to check:
        - Official product manuals (PDF downloads)
        - UK retailer detailed specifications
        - Manufacturer UK website
        - Professional review sites

        Format as:
        **{brand} {model} - CRITICAL SPECIFICATIONS:**

        For each specification, provide:
        - The value/answer
        - Source citation
        - "NOT FOUND" if specification is not available

        Be precise and cite sources for each specification.
        """

        print(f"\n{'='*80}")
        print(f"Researching Missing Specs: {brand} {model}")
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

    def research_all_top_routers(self):
        """Research missing specs for all top routers"""

        # Same router list as verification
        routers_to_research = [
            # Priority routers
            ("DeWalt", "DW625EK"),
            ("Makita", "RP2301FCX"),
            ("Festool", "OF 1400 EQ-Plus"),
            ("HiKOKI", "M12VE"),
            ("Triton", "TRA001"),

            # Secondary routers
            ("Trend", "T7EK"),
            ("Trend", "T10EK"),
            ("Trend", "T11EK"),
            ("Trend", "T12EK"),
            ("Erbauer", "ERB380ROU"),
            ("Triton", "MOF001"),

            # Premium models
            ("Festool", "OF 2200 EB-Plus"),
            ("Bosch", "GOF 1600 CE"),
            ("Bosch", "GOF 2000 CE"),

            # Cordless options
            ("Milwaukee", "M18FR12KIT-0P"),
            ("Metabo", "OFV 18 LTX BL 12"),
        ]

        print("\n" + "="*80)
        print("CRITICAL MISSING SPECIFICATIONS RESEARCH")
        print("="*80)
        print(f"Researching {len(routers_to_research)} router models\n")

        for brand, model in routers_to_research:
            try:
                result = self.research_missing_specs(brand, model)
                self.results.append(result)

                # Display summary
                print(f"✓ {brand} {model} missing specs research complete")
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
        print(f"MISSING SPECS RESEARCH COMPLETE - {len(self.results)} routers analyzed")
        print("="*80)

    def save_results(self):
        """Save missing specs research results"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save JSON
        json_filename = f"missing_specs_research_{timestamp}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'total_routers': len(self.results),
                'specifications': self.results
            }, f, indent=2, ensure_ascii=False)
        print(f"\n✓ JSON saved to {json_filename}")

        # Save Markdown
        md_filename = f"missing_specs_research_{timestamp}.md"
        with open(md_filename, 'w', encoding='utf-8') as f:
            f.write(f"# Critical Missing Specifications Research\n\n")
            f.write(f"**Research Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**Routers Analyzed:** {len(self.results)}\n\n")
            f.write(f"**Research Method:** Perplexity API analysis of product manuals, retailer specs, reviews\n\n")

            f.write(f"## Specifications Researched\n\n")
            f.write(f"- Dust extraction (port diameter, type)\n")
            f.write(f"- Power cord length\n")
            f.write(f"- Included collets (1/4\", 8mm, 1/2\")\n")
            f.write(f"- Safety features (soft start, brake, LED, NVR switch)\n")
            f.write(f"- Electronic features (constant speed, spindle lock)\n")
            f.write(f"- Warranty length and UK support\n")
            f.write(f"- Weight details (net vs. packaged)\n")
            f.write(f"- Router table compatibility\n")
            f.write(f"- Included accessories\n")
            f.write(f"- Noise and vibration levels\n\n")

            f.write(f"## Table of Contents\n\n")
            for i, result in enumerate(self.results, 1):
                anchor = f"{result['brand']}-{result['model']}".lower().replace(' ', '-').replace('/', '')
                f.write(f"{i}. [{result['brand']} {result['model']}](#{anchor})\n")

            f.write("\n---\n")

            for result in self.results:
                anchor_name = f"{result['brand']} {result['model']}"
                f.write(f"\n## {anchor_name}\n\n")
                f.write(f"**Researched:** {result['timestamp']}\n\n")
                f.write(f"### Critical Specifications\n\n")
                f.write(result['content'])
                f.write(f"\n\n### Sources ({len(result['citations'])})\n\n")
                for i, citation in enumerate(result['citations'], 1):
                    f.write(f"{i}. {citation}\n")
                f.write("\n---\n")

        print(f"✓ Markdown saved to {md_filename}")

        return json_filename, md_filename


def main():
    """Main execution"""
    try:
        researcher = MissingSpecsResearcher()

        # Research all top routers
        researcher.research_all_top_routers()

        # Save results
        if researcher.results:
            researcher.save_results()

            # Summary
            print("\n" + "="*80)
            print("MISSING SPECS RESEARCH SUMMARY")
            print("="*80)

            for result in researcher.results:
                content = result['content']
                # Count how many "NOT FOUND" appear
                not_found_count = content.count("NOT FOUND")
                specs_found = f"({len(result['citations'])} sources, {not_found_count} specs unavailable)"
                print(f"✓ {result['brand']} {result['model']} {specs_found}")

            print(f"\nTotal routers researched: {len(researcher.results)}")
        else:
            print("\n⚠ No results collected")

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
