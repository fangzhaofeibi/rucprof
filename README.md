# RUC Professor Education Background Analysis
(Renmin University of China)

Project inspired by [Schools_of_Professors](https://github.com/smilezzm/Schools_of_Professors).
This tool crawls faculty data from RUC college websites and analyzes their educational background (Bachelor's, PhD).

## Project Structure
- `src/`: Source code.
  - `crawler_generic.py`: A configurable crawler.
  - `extractor.py`: Uses LLM (or mock) to extract bio info.
  - `analysis.py`: Generates plots and handles data cleaning with abbreviations (e.g., PKU, THU).
  - `aggregate_all.py`: Aggregates data from all processed schools to generate overall statistics.
  - `colleges.py`: List of RUC colleges and URLs.
- `crawl_finance_custom.py`: Custom crawler for School of Finance (handles JS redirects).
- `crawl_law_custom.py`: Custom crawler for Law School (handles GBK encoding).
- `data/`: Folder to store raw and processed CSV data.
- `output/`: Generated charts and reports.
  - `overall/`: Consolidated analysis of all schools.
- `crawlers_config.json`: Configuration file for selectors.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Generate the configuration template:
   ```bash
   cd src
   python main.py init
   ```

## Usage

### 1. Crawl Data
For general colleges:
```bash
python run.py crawl "信息学院"
```
For specific colleges with custom scripts:
- **School of Finance**: `python crawl_finance_custom.py`
- **Law School**: `python crawl_law_custom.py`

### 2. Extract Information
Run extraction on crawled data:
```bash
python run.py process "data/law_school_raw.csv"
```
This extracts Bachelor/PhD institutions and saves to `_processed.csv`.

### 3. Analyze & Plot
Individual School Analysis:
```bash
python run.py analyze "data/law_school_processed.csv"
```

### 4. Overall Analysis
To generate aggregate charts (PhD Origin Heatmap, Inbreeding Comparison, etc.):
```bash
python src/aggregate_all.py
```
This will read all `*_processed.csv` files in `data/` and output charts to `output/overall/`.

## Notes
- "Inbreeding" rate refers to the percentage of faculty who obtained their PhD from RUC.
- The analysis uses specific abbreviations (e.g., "Peking University" -> "PKU") for cleaner visualization.
