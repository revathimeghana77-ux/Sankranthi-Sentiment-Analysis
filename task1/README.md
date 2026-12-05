# Sankranthi Business Sentiment Intelligence System

An AI-powered Python project that collects and analyses online information related to Sankranthi, Pongal and Makara Sankranti across five South Indian states.

The project uses Tavily Search API to collect articles and Google Gemini through LangChain to analyse festival relevance, business sectors and sentiment.

## Project Overview

Sankranthi and Pongal are important harvest festivals celebrated across South India. During this period, different business sectors such as retail, agriculture, tourism and hospitality may experience seasonal activities.

The objective of this project is to collect relevant online information and use AI to understand business-related signals across:

- Andhra Pradesh
- Telangana
- Tamil Nadu
- Karnataka
- Kerala

The collected information is analysed and consolidated into a structured JSON report.

## Technologies Used

- Python
- LangChain
- Google Gemini API
- Tavily Search API
- JSON
- Prompt Engineering

## Project Workflow

The project follows five main stages:

1. **Data Collection:** Tavily Search collects Sankranthi-related articles for each state.
2. **Data Cleaning:** Python checks missing values, removes duplicate URLs and cleans article content.
3. **Article Categorisation:** Articles are classified into business, agriculture, culture and tourism categories using keywords.
4. **AI Analysis:** Google Gemini analyses each article to identify festival relevance, business sectors, sentiment, evidence and time period.
5. **Regional Consolidation:** Python combines the AI analysis and generates a final JSON report.

## Project Results

A total of 25 articles were collected and analysed.

### Regional Coverage

| State | Articles Analysed |
|---|---:|
| Andhra Pradesh | 5 |
| Telangana | 5 |
| Tamil Nadu | 5 |
| Karnataka | 5 |
| Kerala | 5 |
| **Total** | **25** |

### Sentiment Analysis

| Sentiment | Articles | Percentage |
|---|---:|---:|
| Positive | 14 | 56% |
| Neutral | 7 | 28% |
| Negative | 2 | 8% |
| Insufficient Evidence | 2 | 8% |

### Business Sector Mentions

| Business Sector | Mentions |
|---|---:|
| Retail | 17 |
| Agriculture | 17 |
| Tourism | 9 |
| Hospitality | 7 |
| Transportation | 4 |

Other identified sectors included automotive, jewellery, apparel, FMCG and textiles.

*Note: Sector counts represent AI-identified mentions, not measured sales or market size. One article can mention multiple sectors.*

## Project Structure

```text
sankranthi-sentiment/
│
├── data/
│   ├── raw/
│   │   └── sankranthi_search_results.json
│   │
│   └── processed/
│       ├── cleaned_articles.json
│       ├── data_quality_report.json
│       └── analyzed_articles.json
│
├── src/
│   ├── config.py
│   ├── llm.py
│   ├── data_collector.py
│   ├── data_cleaner.py
│   ├── article_analyzer.py
│   └── analysis_report.py
│
├── output/
│   └── sankranthi_final_report.json
│
├── main_report.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd sankranthi-sentiment
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never upload your `.env` file or expose your API keys on GitHub.

## Running the Project

Run the following commands from the project root:

**Step 1: Collect articles**

```bash
python -m src.data_collector
```

**Step 2: Clean the collected data**

```bash
python -m src.data_cleaner
```

**Step 3: Analyse articles using Gemini**

```bash
python -m src.article_analyzer
```

**Step 4: Generate the final report**

```bash
python main_report.py
```

The final report will be generated at:

```text
output/sankranthi_final_report.json
```

## Key Features

- Automated article collection across five South Indian states.
- Duplicate URL detection.
- Missing-value and content-quality checks.
- Keyword-based article categorisation.
- AI-powered article-level sentiment analysis.
- Business sector identification.
- Regional analysis and JSON report generation.

## Limitations

- The initial dataset contains only 25 collected articles.
- Publication dates were missing for all 25 articles.
- Historical information cannot be treated as a confirmed 2027 forecast.
- Sentiment results reflect collected article content, not actual consumer spending or sales.
- AI-generated findings may require manual verification against original sources.
- Keyword-based categorisation may not always understand the full context of an article.

## Future Improvements

- Collect more reliable and date-verified sources.
- Increase the number of articles collected for each state.
- Improve source-quality validation.
- Add regional and sector-level comparisons.
- Validate AI-generated findings against original articles.
- Improve sentiment analysis with larger datasets.

## Author

**Name:** Revathi  
**GitHub Profile:** https://github.com/revathimeghana77-ux

Developed as a Python and Generative AI portfolio project to explore regional business sentiment around Sankranthi 2027.