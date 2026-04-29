import requests
import json
import csv
from collections import Counter
import os

# Step 1: Set up the drug name to search
# You can change this to any drug you want to research
DRUG_NAME = "aspirin"

# Step 2: Build the openFDA API URL
# openFDA API format: https://api.fda.gov/drug/event.json?search=[QUERY]&limit=[NUMBER]
# This URL searches for adverse events reported for a specific drug
api_base_url = "https://api.fda.gov/drug/event.json"
search_query = f'patient.drug.medicinalproduct:"{DRUG_NAME}"'
api_limit = 100  # Get up to 100 reports
api_url = f"{api_base_url}?search={search_query}&limit={api_limit}"

print(f"Searching for adverse reactions to: {DRUG_NAME}")
print(f"API URL: {api_url}\n")

try:
    # Step 3: Call the API using requests
    print("Calling openFDA API...")
    response = requests.get(api_url, timeout=10)

    # Check if the request was successful (status code 200)
    if response.status_code != 200:
        print(f"Error: API returned status code {response.status_code}")
        exit()

    # Step 4: Parse the JSON response
    data = response.json()

    # Check if we got any results
    if "results" not in data or len(data["results"]) == 0:
        print(f"No adverse event reports found for {DRUG_NAME}")
        exit()

    # Extract the number of reports found
    num_reports = len(data["results"])
    print(f"Found {num_reports} reports\n")

    # Step 5: Extract adverse reaction terms from the response
    # Reactions are nested under patient.reaction
    all_reactions = []

    for report in data["results"]:
        if "patient" in report and "reaction" in report["patient"]:
            # reaction is a list of reaction objects
            for reaction in report["patient"]["reaction"]:
                if "reactionmeddrapt" in reaction:
                    # reactionmeddrapt is the reaction term
                    reaction_term = reaction["reactionmeddrapt"]
                    all_reactions.append(reaction_term)

    if len(all_reactions) == 0:
        print("No adverse reactions found in the reports")
        exit()

    # Step 6: Count and find the top 5 reactions
    reaction_counts = Counter(all_reactions)
    top_5_reactions = reaction_counts.most_common(5)

    print("Top 5 Adverse Reactions:")
    print("-" * 40)
    for i, (reaction, count) in enumerate(top_5_reactions, 1):
        print(f"{i}. {reaction}: {count} reports")

    # Step 7: Create outputs directory if it doesn't exist
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    # Step 8: Save results to CSV file
    csv_file = os.path.join(output_dir, "top_reactions.csv")
    with open(csv_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Reaction", "Count"])
        for reaction, count in top_5_reactions:
            writer.writerow([reaction, count])
    print(f"\nResults saved to {csv_file}")

    # Step 9: Create summary text file
    summary_file = os.path.join(output_dir, "summary.txt")
    with open(summary_file, "w") as f:
        f.write("openFDA ADVERSE REACTION ANALYSIS\n")
        f.write("=" * 50 + "\n\n")

        f.write(f"DRUG SEARCHED: {DRUG_NAME.upper()}\n")
        f.write(f"API ENDPOINT: {api_base_url}\n")
        f.write(f"SEARCH QUERY: {search_query}\n\n")

        f.write(f"NUMBER OF REPORTS RETRIEVED: {num_reports}\n")
        f.write(f"TOTAL ADVERSE REACTIONS FOUND: {len(all_reactions)}\n\n")

        f.write("TOP 5 ADVERSE REACTIONS:\n")
        f.write("-" * 50 + "\n")
        for i, (reaction, count) in enumerate(top_5_reactions, 1):
            f.write(f"{i}. {reaction}: {count} reports\n")

        f.write("\n" + "=" * 50 + "\n")
        f.write("IMPORTANT LIMITATIONS:\n")
        f.write("-" * 50 + "\n")
        f.write("1. SPONTANEOUS REPORTING: These reports are submitted voluntarily,\n")
        f.write("   not all adverse reactions are reported.\n\n")
        f.write("2. NO CAUSATION: Just because a reaction is reported does not mean\n")
        f.write("   the drug caused it. People take multiple medications.\n\n")
        f.write("3. REPORTING BIAS: Serious reactions are more likely to be reported\n")
        f.write("   than mild ones.\n\n")
        f.write("4. INCOMPLETE DATA: Reaction details may be missing in some reports.\n\n")
        f.write("5. NOT MEDICAL ADVICE: This data is for educational purposes only.\n")
        f.write("   Consult a doctor about any health concerns.\n")

    print(f"Summary saved to {summary_file}\n")
    print("Analysis complete!")

except requests.exceptions.Timeout:
    print("Error: The API request timed out. The server took too long to respond.")
except requests.exceptions.ConnectionError:
    print("Error: Could not connect to the openFDA API. Check your internet connection.")
except requests.exceptions.RequestException as e:
    print(f"Error: An error occurred while calling the API: {e}")
except json.JSONDecodeError:
    print("Error: Could not parse the JSON response from the API.")
except Exception as e:
    print(f"Unexpected error: {e}")
