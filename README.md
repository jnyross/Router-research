# Router Research Tool

AI-powered research tool for finding and comparing woodworking routers with 1/2 inch collets available in the UK.

## Overview

This project uses the **Perplexity AI API** to conduct comprehensive web research on woodworking routers, gathering real-time pricing, specifications, and availability from major UK retailers.

## Features

- 🔍 **AI-Powered Research**: Uses Perplexity's Sonar Pro model for accurate web research
- 💰 **Real-Time Pricing**: Gets current prices from UK retailers
- 📊 **Multiple Output Formats**: Saves results as both JSON and Markdown
- 🏪 **UK Retailers**: Searches Screwfix, Toolstation, Amazon UK, Machine Mart, Axminster Tools, and more
- 📝 **Citations**: Includes source citations for all information

## Latest Research Results

**Date:** October 25, 2025

### 🎉 Phase 1 Expansion Complete! ✅ NEW

**Phase 1 Implementation Status:** ✅ **ALL PRIORITIES COMPLETE**

Based on expert AI consensus (Gemini 2.5 Pro, GPT-5 Pro, Grok-4), we've implemented three high-impact improvements:

1. ✅ **User Review & Sentiment Analysis** - 11 routers analyzed from UK retailers
2. ✅ **Critical Missing Specifications** - Dust ports, collets, warranties, safety features
3. ✅ **Task-Based Recommendations** - 7 use cases with personalized guidance

**See:** `PHASE_1_COMPLETION_SUMMARY.md` for full details

---

### Comprehensive Research Completed! ✅

**Routers Found:** 30+ unique models with live pricing
**Retailers Researched:** 10 major UK retailers
**Total Research Document:** 1,027 lines of detailed information
**Price Range:** £99.99 (Erbauer) to £449+ (Professional models)

### Best Deals Found:
- **Best Budget:** Erbauer ERB380ROU @ Screwfix - £99.99
- **Best Value Pro:** HiKOKI M12VE @ Axminster - £164 🆕
- **Best Professional:** DeWalt DW625EK @ Screwfix - £299.99
- **Best Heavy-Duty:** Makita RP2301FCX @ Screwfix - £349.99
- **Most Versatile:** Triton TRA001 @ Axminster - £249
- **Best Cordless:** Milwaukee M18FR12KIT-0P - £407.50 🆕
- **Premium Choice:** Festool OF 2200 EB - £700+ 🆕

### Key Research Files:

#### 🎉 Phase 1 Expansion (NEW):
- **`PHASE_1_COMPLETION_SUMMARY.md`** ⭐⭐⭐⭐⭐ **PHASE 1 COMPLETE** - Full summary of improvements & impact
- **`TASK_BASED_RECOMMENDATIONS.md`** ⭐⭐⭐⭐⭐ **TASK-BASED BUYING GUIDE** - Find the perfect router for YOUR use case
- **`user_review_research_20251025_121810.md`** ⭐⭐⭐⭐ **USER REVIEWS & SENTIMENT** - Real UK user experiences
- **`missing_specs_research_20251025_122318.md`** ⭐⭐⭐⭐ **CRITICAL MISSING SPECS** - Dust ports, collets, warranties, safety

#### Core Research:
- **`COMPLETE_ROUTER_SPECIFICATIONS_TABLE.md`** ⭐⭐⭐⭐ **COMPLETE SPECIFICATIONS TABLE** - All routers with specs & links
- **`CORRECTED_EXPERT_RECOMMENDATION.md`** ⭐⭐⭐ **PERSONALIZED RECOMMENDATION** - Expert AI analysis (CORRECTED)
- **`specification_verification_20251025_115920.md`** ✅ **VERIFIED SPECS** - 16 routers verified via Perplexity API

#### Planning & Strategy:
- **`EXPERT_EXPANSION_RECOMMENDATIONS.md`** ⭐⭐⭐⭐ **ROADMAP** - Multi-model AI consensus (Phase 1-3 Plan)
- **`COMPLETE_BRAND_SUMMARY.md`** ⭐⭐ Complete 32-brand analysis
- **`COMPREHENSIVE_SUMMARY.md`** ⭐ Price comparison & buying guide (original 10 brands)
- **`retailer_research_20251025_111046.md`** - Full 1,027-line retailer research
- **`brand_research_20251025_113132.md`** - 22 additional brands researched
- **`retailer_research_20251025_111046.json`** - Structured retailer data
- **`brand_research_20251025_113132.json`** - Structured brand data
- ~~**`FINAL_EXPERT_RECOMMENDATION.md`**~~ - SUPERSEDED (contained battery compatibility error)

### Complete Market Coverage:
- **32 brands researched** (DeWalt, Makita, Bosch, Trend, Triton, Festool, Milwaukee, Metabo, HiKOKI, and 23 more)
- **17 brands WITH 1/2" routers** ✅
- **15 brands WITHOUT 1/2" routers** ❌
- **40+ distinct models** with specifications and pricing

## Setup

### Prerequisites
- Python 3.8 or higher
- Perplexity API key ([Get one here](https://www.perplexity.ai/))

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/router-research.git
cd router-research
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file with your API key:
```bash
echo "PERPLEXITY_API_KEY=your_api_key_here" > .env
```

## Usage

### Basic Usage

Run the research script:
```bash
python research_routers.py
```

The script will:
1. Query Perplexity AI for UK router information
2. Display results in the terminal
3. Save results to timestamped JSON and Markdown files

### Output Files

- `router_results_YYYYMMDD_HHMMSS.json` - Structured JSON data
- `router_results_YYYYMMDD_HHMMSS.md` - Human-readable Markdown report

## Project Structure

```
router-research/
├── .env                      # API key (not committed to git)
├── .gitignore               # Git ignore rules
├── requirements.txt         # Python dependencies
├── research_routers.py      # Main research script
├── README.md               # This file
├── venv/                   # Virtual environment (not committed)
└── router_results_*.{json,md}  # Research results
```

## API Information

This tool uses the **Perplexity API** with the following configuration:

- **Model**: `sonar-pro` (optimized for web research)
- **Temperature**: 0.2 (lower for factual accuracy)
- **Features**: Citations, real-time web search

### API Costs
Check current pricing at [Perplexity Pricing](https://docs.perplexity.ai/pricing)

## Customization

### Change Research Query

Edit the `research_routers()` method in `research_routers.py` to customize:
- Product specifications
- Retailers to search
- Number of results
- Price ranges

### Use Different Model

Change the model parameter in the query:
```python
self.query(prompt, model="sonar")  # Options: sonar, sonar-pro, sonar-reasoning
```

## Why Perplexity?

After researching the best AI models for web research in 2025, Perplexity was chosen because:

1. **Purpose-Built for Research**: Designed specifically for web search and fact-finding
2. **Real-Time Citations**: Every fact is backed by source citations
3. **No Training Cutoff**: Always searches current web data
4. **Price Comparison Expertise**: Excels at product research and pricing
5. **API Access**: Easy integration for automated research

### Alternative Models Considered:
- **ChatGPT Deep Research**: Better for long-form synthesis (36+ page reports)
- **Gemini 2.5 Pro**: Better for academic research with massive context windows
- **Claude**: Better for technical documentation and code analysis

## Research Findings: Best AI Models for Web Research (2025)

For reference, here are the top AI models evaluated for this project:

### Function Calling & Tool Use Leaders:
- OpenAI GPT-4o, o3, o4-mini
- Google Gemini 1.5 Flash, Gemini 2.5 Pro
- Anthropic Claude Sonnet 3.5, Claude 4
- Meta Llama 3.1 (best open-source option)

### Web Search Capabilities:
- **Perplexity**: ⭐ Best for product research and price comparison
- **ChatGPT**: Best for comprehensive multi-source synthesis
- **Gemini**: Best for academic research with large documents
- **Claude**: Best for technical documentation

## Contributing

Feel free to submit issues or pull requests to improve the research functionality.

## License

MIT License

## Security Note

⚠️ Never commit your `.env` file or share your API key publicly. The `.gitignore` file is configured to protect your API key.

## Future Enhancements

Potential improvements:
- [ ] Add price tracking over time
- [ ] Email notifications for price drops
- [ ] Compare multiple product categories
- [ ] Web interface for viewing results
- [ ] Integration with Google Sheets
- [ ] Automated scheduled research runs
