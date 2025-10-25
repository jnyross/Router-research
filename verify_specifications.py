#!/usr/bin/env python3
"""
Verify Router Specifications using Perplexity API
Verifies plunge depth, power, price, and other key specs for top routers
"""

import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv
import time

load_dotenv()

class SpecificationVerifier:
    """Verify router specifications using Perplexity API"""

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
                    "content": "You are a technical specification verification specialist. Provide exact specifications with sources."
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

    def verify_router(self, brand, model):
        """Verify specifications for a specific router"""
        prompt = f"""
        Verify the EXACT specifications for the {brand} {model} woodworking router available in the UK (October 2025).

        Please confirm or correct these specifications from official sources:
        1. **Maximum Plunge Depth** (in millimeters) - CRITICAL
        2. **Motor Power** (in Watts or Volts for cordless)
        3. **Speed Range** (RPM)
        4. **Current UK Price** (in GBP)
        5. **Weight** (in kg)
        6. **Collet Size** (confirm 1/2" / 12.7mm capability)
        7. **Type** (Plunge/Fixed/Dual mode/Cordless)

        Sources to check:
        - UK retailer websites (Screwfix, Toolstation, Axminster, Amazon UK)
        - Manufacturer official UK specifications
        - Product manuals and datasheets

        Format your response as:
        **{brand} {model} - VERIFIED SPECIFICATIONS:**
        - Plunge Depth: XXmm (Source: ...)
        - Power: XXW or XXV (Source: ...)
        - Speed: X,XXX-XX,XXX RPM (Source: ...)
        - UK Price: £XXX (Retailer: ..., Date: ...)
        - Weight: X.Xkg (Source: ...)
        - Collet: 1/2" (12.7mm) - confirmed/via adapter
        - Type: Plunge/Fixed/Dual/Cordless

        If ANY specification cannot be verified, state "UNVERIFIED" with reason.
        """

        print(f"\n{'='*80}")
        print(f"Verifying: {brand} {model}")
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

    def verify_all_top_routers(self):
        """Verify specifications for all top recommended routers"""

        # Top routers to verify (based on recommendations)
        routers_to_verify = [
            # Priority verifications
            ("DeWalt", "DW625EK"),
            ("Makita", "RP2301FCX"),
            ("Festool", "OF 1400 EQ-Plus"),
            ("HiKOKI", "M12VE"),
            ("Triton", "TRA001"),

            # Secondary verifications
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
        print("COMPREHENSIVE SPECIFICATION VERIFICATION")
        print("="*80)
        print(f"Verifying {len(routers_to_verify)} router models\n")

        for brand, model in routers_to_verify:
            try:
                result = self.verify_router(brand, model)
                self.results.append(result)

                # Display summary
                print(f"✓ {brand} {model} verification complete")
                print(f"  Citations: {len(result['citations'])}")

                # Brief preview
                content_preview = result['content'][:200].replace('\n', ' ')
                print(f"  Preview: {content_preview}...")

                # Respectful delay (Perplexity rate limits)
                time.sleep(3)

            except Exception as e:
                print(f"✗ Error verifying {brand} {model}: {e}")
                continue

        print("\n" + "="*80)
        print(f"VERIFICATION COMPLETE - {len(self.results)} routers verified")
        print("="*80)

    def save_results(self):
        """Save verification results"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save JSON
        json_filename = f"specification_verification_{timestamp}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'total_routers': len(self.results),
                'verifications': self.results
            }, f, indent=2, ensure_ascii=False)
        print(f"\n✓ JSON saved to {json_filename}")

        # Save Markdown
        md_filename = f"specification_verification_{timestamp}.md"
        with open(md_filename, 'w', encoding='utf-8') as f:
            f.write(f"# Router Specification Verification Report\n\n")
            f.write(f"**Verification Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**Routers Verified:** {len(self.results)}\n\n")
            f.write(f"**Verification Method:** Perplexity API (sonar-pro model)\n\n")
            f.write(f"## Table of Contents\n\n")

            for i, result in enumerate(self.results, 1):
                anchor = f"{result['brand']}-{result['model']}".lower().replace(' ', '-').replace('/', '')
                f.write(f"{i}. [{result['brand']} {result['model']}](#{anchor})\n")

            f.write("\n---\n")

            for result in self.results:
                anchor_name = f"{result['brand']} {result['model']}"
                f.write(f"\n## {anchor_name}\n\n")
                f.write(f"**Verified:** {result['timestamp']}\n\n")
                f.write(f"### Verified Specifications\n\n")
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
        verifier = SpecificationVerifier()

        # Verify all top routers
        verifier.verify_all_top_routers()

        # Save results
        if verifier.results:
            verifier.save_results()

            # Summary
            print("\n" + "="*80)
            print("VERIFICATION SUMMARY")
            print("="*80)

            for result in verifier.results:
                # Check if specifications were verified
                content = result['content'].lower()
                if "verified" in content and "unverified" not in content[:500]:
                    print(f"✓ {result['brand']} {result['model']}: VERIFIED ({len(result['citations'])} sources)")
                else:
                    print(f"⚠ {result['brand']} {result['model']}: NEEDS REVIEW")

            print(f"\nTotal verifications: {len(verifier.results)}")
        else:
            print("\n⚠ No results collected")

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
