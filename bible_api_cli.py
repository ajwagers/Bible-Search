import requests
import csv
import sys
import argparse

API_URL = "https://api.biblesupersearch.com/api"
DEFAULT_BIBLE = "web"  # World English Bible

def query_bible_supersearch_advanced(
    search_all=None, search_any=None, search_one=None, search_none=None, search_phrase=None, bible=DEFAULT_BIBLE
):
    params = {"bible": bible, "page_all": True}
    if search_all:
        params["search_all"] = search_all
    if search_any:
        params["search_any"] = search_any
    if search_one:
        params["search_one"] = search_one
    if search_none:
        params["search_none"] = search_none
    if search_phrase:
        params["search_phrase"] = search_phrase

    response = requests.get(API_URL, params=params)
    if response.status_code != 200:
        raise Exception(f"Failed to fetch results: {response.status_code}")
    data = response.json()
    # print(data)  # Uncomment for debugging

    results = []
    for item in data.get("results", []):
        reference = f"{item['book_name']} {item['chapter_verse']}"
        verse_dict = item['verses'][bible]
        for chapter, verses in verse_dict.items():
            for verse_num, verse_data in verses.items():
                verse_text = verse_data.get('text', '')
                results.append({"reference": reference, "text": verse_text})
    return results

def query_bible_supersearch_reference(reference, bible=DEFAULT_BIBLE):
    params = {
        "bible": bible,
        "passage": reference
    }
    response = requests.get(API_URL, params=params)
    if response.status_code != 200:
        raise Exception(f"Failed to fetch results: {response.status_code}")
    data = response.json()
    # print(data)  # Uncomment for debugging
    return data.get("verses", [])

def write_csv(results, output_file):
    with open(output_file, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Reference", "Verse Text"])
        for hit in results:
            reference = hit.get("reference", "")
            verse_text = hit.get("text", "")
            writer.writerow([reference, verse_text])

def main():
    parser = argparse.ArgumentParser(description="Bible SuperSearch CLI: Advanced search by keyword or reference.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--reference', type=str, help='Bible reference (e.g., "John 3:16")')
    group.add_argument('--search_all', type=str, help='All words must be present')
    group.add_argument('--search_any', type=str, help='Any word may be present')
    group.add_argument('--search_one', type=str, help='At least one word must be present')
    group.add_argument('--search_none', type=str, help='Exclude verses containing these words')
    group.add_argument('--search_phrase', type=str, help='Exact phrase search')
    parser.add_argument('--bible', type=str, default=DEFAULT_BIBLE, help='Bible translation code (default: web)')
    parser.add_argument('output', type=str, help='Output CSV file')
    args = parser.parse_args()

    if args.reference:
        results = query_bible_supersearch_reference(args.reference, args.bible)
        print(f"{len(results)} result(s) found for reference '{args.reference}'.")
    else:
        results = query_bible_supersearch_advanced(
            search_all=args.search_all,
            search_any=args.search_any,
            search_one=args.search_one,
            search_none=args.search_none,
            search_phrase=args.search_phrase,
            bible=args.bible
        )
        print(f"{len(results)} results found for advanced search.")

    write_csv(results, args.output)
    print(f"Results saved to {args.output}")

if __name__ == "__main__":
    main()
