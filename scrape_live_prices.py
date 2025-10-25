#!/usr/bin/env python3
"""
Live Price Scraper for UK Router Retailers
Scrapes actual live prices from UK retailer websites
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import time
import re
from urllib.parse import urljoin, quote_plus

class RouterScraper:
    """Scrape live router prices from UK retailers"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-GB,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        }
        self.results = []

    def search_screwfix(self, search_term="router 1/2 collet"):
        """Scrape Screwfix for routers"""
        print("\n🔍 Searching Screwfix...")

        search_url = f"https://www.screwfix.com/search?search={quote_plus(search_term)}"

        try:
            response = requests.get(search_url, headers=self.headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # Find product tiles
            products = soup.find_all('li', class_='search-results__item')

            for product in products:
                try:
                    title_elem = product.find('a', class_='product__name')
                    if not title_elem:
                        continue

                    title = title_elem.get_text(strip=True)
                    link = urljoin("https://www.screwfix.com", title_elem.get('href', ''))

                    price_elem = product.find('p', class_='price')
                    price = price_elem.get_text(strip=True) if price_elem else "N/A"

                    # Extract numeric price
                    price_match = re.search(r'£(\d+\.?\d*)', price)
                    price_numeric = float(price_match.group(1)) if price_match else None

                    self.results.append({
                        'retailer': 'Screwfix',
                        'product_name': title,
                        'price': price,
                        'price_numeric': price_numeric,
                        'url': link,
                        'timestamp': datetime.now().isoformat()
                    })

                    print(f"  ✓ Found: {title} - {price}")
                except Exception as e:
                    continue

            print(f"  Found {len([r for r in self.results if r['retailer'] == 'Screwfix'])} products at Screwfix")

        except Exception as e:
            print(f"  ✗ Error scraping Screwfix: {e}")

    def search_toolstation(self, search_term="router 1/2"):
        """Scrape Toolstation for routers"""
        print("\n🔍 Searching Toolstation...")

        search_url = f"https://www.toolstation.com/search?q={quote_plus(search_term)}"

        try:
            response = requests.get(search_url, headers=self.headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # Find product cards
            products = soup.find_all('div', class_='product-tile')

            for product in products:
                try:
                    title_elem = product.find('h3', class_='product-name')
                    if not title_elem:
                        continue

                    title = title_elem.get_text(strip=True)

                    link_elem = product.find('a', class_='product-link')
                    link = urljoin("https://www.toolstation.com", link_elem.get('href', '')) if link_elem else ""

                    price_elem = product.find('span', class_='price')
                    price = price_elem.get_text(strip=True) if price_elem else "N/A"

                    # Extract numeric price
                    price_match = re.search(r'£(\d+\.?\d*)', price)
                    price_numeric = float(price_match.group(1)) if price_match else None

                    self.results.append({
                        'retailer': 'Toolstation',
                        'product_name': title,
                        'price': price,
                        'price_numeric': price_numeric,
                        'url': link,
                        'timestamp': datetime.now().isoformat()
                    })

                    print(f"  ✓ Found: {title} - {price}")
                except Exception as e:
                    continue

            print(f"  Found {len([r for r in self.results if r['retailer'] == 'Toolstation'])} products at Toolstation")

        except Exception as e:
            print(f"  ✗ Error scraping Toolstation: {e}")

    def search_amazon_uk(self, search_term="router 1/2 inch collet woodworking"):
        """Scrape Amazon UK for routers"""
        print("\n🔍 Searching Amazon UK...")
        print("  Note: Amazon may block automated requests - results may be limited")

        search_url = f"https://www.amazon.co.uk/s?k={quote_plus(search_term)}"

        try:
            response = requests.get(search_url, headers=self.headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # Find product cards
            products = soup.find_all('div', {'data-component-type': 's-search-result'})

            for product in products:
                try:
                    title_elem = product.find('h2', class_='s-line-clamp-2')
                    if not title_elem:
                        continue

                    title_link = title_elem.find('a')
                    if not title_link:
                        continue

                    title = title_link.get_text(strip=True)
                    link = urljoin("https://www.amazon.co.uk", title_link.get('href', ''))

                    price_elem = product.find('span', class_='a-price-whole')
                    price_decimal = product.find('span', class_='a-price-fraction')

                    if price_elem:
                        price = f"£{price_elem.get_text(strip=True)}"
                        if price_decimal:
                            price += f".{price_decimal.get_text(strip=True)}"

                        # Extract numeric price
                        price_match = re.search(r'£(\d+\.?\d*)', price)
                        price_numeric = float(price_match.group(1)) if price_match else None

                        self.results.append({
                            'retailer': 'Amazon UK',
                            'product_name': title,
                            'price': price,
                            'price_numeric': price_numeric,
                            'url': link,
                            'timestamp': datetime.now().isoformat()
                        })

                        print(f"  ✓ Found: {title[:60]}... - {price}")
                except Exception as e:
                    continue

            print(f"  Found {len([r for r in self.results if r['retailer'] == 'Amazon UK'])} products at Amazon UK")

        except Exception as e:
            print(f"  ✗ Error scraping Amazon UK: {e}")

    def scrape_all(self):
        """Scrape all supported retailers"""
        print("="*80)
        print("LIVE PRICE SCRAPER - UK Router Retailers")
        print("="*80)

        # Scrape each retailer with a delay to be respectful
        self.search_screwfix("router 1/2 collet")
        time.sleep(2)

        self.search_screwfix("plunge router 12.7mm")
        time.sleep(2)

        self.search_toolstation("router 1/2")
        time.sleep(2)

        self.search_toolstation("plunge router 12.7")
        time.sleep(2)

        self.search_amazon_uk("router 1/2 inch collet woodworking")
        time.sleep(2)

        self.search_amazon_uk("plunge router 12.7mm collet")

        print("\n" + "="*80)
        print(f"SCRAPING COMPLETE - {len(self.results)} products found")
        print("="*80)

    def save_results(self):
        """Save scraping results"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save JSON
        json_filename = f"scraped_prices_{timestamp}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'total_products': len(self.results),
                'products': self.results
            }, f, indent=2, ensure_ascii=False)
        print(f"\n✓ Results saved to {json_filename}")

        # Save Markdown
        md_filename = f"scraped_prices_{timestamp}.md"
        with open(md_filename, 'w', encoding='utf-8') as f:
            f.write(f"# Live Router Prices - UK Retailers\n\n")
            f.write(f"**Scraped:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**Total Products Found:** {len(self.results)}\n\n")

            # Group by retailer
            retailers = {}
            for result in self.results:
                retailer = result['retailer']
                if retailer not in retailers:
                    retailers[retailer] = []
                retailers[retailer].append(result)

            for retailer, products in retailers.items():
                f.write(f"\n## {retailer} ({len(products)} products)\n\n")

                # Sort by price
                products_sorted = sorted(products, key=lambda x: x['price_numeric'] if x['price_numeric'] else 99999)

                for product in products_sorted:
                    f.write(f"### {product['product_name']}\n")
                    f.write(f"- **Price:** {product['price']}\n")
                    f.write(f"- **Link:** {product['url']}\n\n")

        print(f"✓ Markdown report saved to {md_filename}")

        return json_filename, md_filename


def main():
    """Main execution"""
    scraper = RouterScraper()

    # Scrape all retailers
    scraper.scrape_all()

    # Save results
    if scraper.results:
        scraper.save_results()

        # Display summary
        print("\n" + "="*80)
        print("SUMMARY BY RETAILER")
        print("="*80)

        retailers = {}
        for result in scraper.results:
            retailer = result['retailer']
            retailers[retailer] = retailers.get(retailer, 0) + 1

        for retailer, count in retailers.items():
            print(f"{retailer}: {count} products")
    else:
        print("\n⚠ No results found. Retailers may be blocking automated requests.")
        print("Consider using browser automation (Selenium/Playwright) for better results.")


if __name__ == "__main__":
    main()
