# Bible SuperSearch CLI

A command-line tool to search the [Bible SuperSearch API](https://biblesupersearch.com/api-documentation/) by advanced keyword options or by reference, and output results to a CSV file.

## Features
- Advanced search options:
  - All words must be present (`--search_all`)
  - Any word may be present (`--search_any`)
  - At least one word must be present (`--search_one`)
  - Exclude verses containing these words (`--search_none`)
  - Exact phrase search (`--search_phrase`)
- Query a specific verse or passage by reference (e.g., "John 3:16")
- Choose a Bible translation (default: World English Bible)
- Output results in CSV format with columns: Reference, Verse Text

## Requirements
- Python 3.7+
- `requests` library (install with `pip install requests`)

## Usage

```
python bible_api_cli.py [SEARCH_OPTION] [--bible TRANSLATION_CODE] output.csv
```

Where `[SEARCH_OPTION]` is **one** of:
- `--reference "Book Chapter:Verse"`  
- `--search_all "words"`  
- `--search_any "words"`  
- `--search_one "words"`  
- `--search_none "words"`  
- `--search_phrase "exact phrase"`

### Examples

**Search for all words:**
```
python bible_api_cli.py --search_all "kingdom God" results.csv
```

**Search for any word:**
```
python bible_api_cli.py --search_any "kingdom grace" results.csv
```

**Search for at least one word:**
```
python bible_api_cli.py --search_one "kingdom grace" results.csv
```

**Exclude verses containing certain words:**
```
python bible_api_cli.py --search_none "sin evil" results.csv
```

**Search for an exact phrase:**
```
python bible_api_cli.py --search_phrase "kingdom of God" results.csv
```

**Query by reference:**
```
python bible_api_cli.py --reference "John 3:16" john3_16.csv
```

**Specify a different translation (see [Bible SuperSearch Bible Codes](https://biblesupersearch.com/api-documentation/#bibles)):**
```
python bible_api_cli.py --search_phrase "kingdom of God" --bible kjv results.csv
```

## Arguments
- `--reference` : Bible reference (e.g., "John 3:16")
- `--search_all` : All words must be present
- `--search_any` : Any word may be present
- `--search_one` : At least one word must be present
- `--search_none` : Exclude verses containing these words
- `--search_phrase` : Exact phrase search
- `--bible` : Bible translation code (default: `web` for World English Bible)
- `output` : Output CSV file name

**Note:** You must specify exactly one search option (`--reference`, `--search_all`, `--search_any`, `--search_one`, `--search_none`, or `--search_phrase`).

## Output
The output CSV will have two columns:
- Reference
- Verse Text

## API
This script uses the [Bible SuperSearch API](https://biblesupersearch.com/api-documentation/) for advanced keyword and reference search.

## License
This project is for personal and educational use. Please respect Bible SuperSearch's terms of service
