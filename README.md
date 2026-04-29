# openFDA Safety Signal API Demo

A beginner-friendly Python project that teaches you how to call an API by searching for drug adverse reactions in the openFDA database.

## Files in this projects

 1. main.py - The core application
  - Contains your actual code/logic
  - For Python projects, this is usually the entry point
  - Name can vary: app.py, script.py, index.js (for JavaScript), etc.

  2. requirements.txt - Project dependencies
  - Lists all Python packages your code needs
  - Example: requests, pandas, etc.
  - Others use: package.json (Node.js), Gemfile (Ruby), go.mod (Go)

  3. README.md - Project documentation
  - What: Explains what your project does
  - Why: Helps others (and future you) understand the purpose
  - How to use: Installation and running instructions
  - First thing people read on GitHub

  4. .gitignore - Git configuration
  - Tells Git which files to ignore (don't upload to GitHub)
  - Prevents uploading: sensitive data, large files, cache folders
  - Example: .env (passwords), node_modules/, __pycache__/

  5. outputs/ - Results directory
  - Stores generated files (CSV, text, images, etc.)
  - Usually ignored by Git (in .gitignore)

## What This Project Does

This project queries the **openFDA Drug Adverse Event API** to find adverse reactions reported for a specific drug. It:
- Calls a real public API using Python
- Parses the JSON response
- Finds the top 5 most-reported adverse reactions
- Saves results to a CSV file and summary text file

Perfect for learning how APIs work in practice!

## What is an API?

An **API** (Application Programming Interface) is a way for programs to talk to each other over the internet.

Think of it like a restaurant:
- **You** = Your Python program
- **API** = The restaurant's waiter
- **Request** = You tell the waiter "I want to know about reactions to aspirin"
- **Response** = The waiter brings back a list of reactions from the kitchen

In this project, we're the customer, openFDA is the restaurant, and we're asking for information about drug safety.

## The openFDA API

**What is openFDA?**
openFDA is a free public API run by the FDA that lets anyone access drug safety information.

**The API URL we use:**
```
https://api.fda.gov/drug/event.json?search=patient.drug.generic_name:"aspirin"&limit=100
```

Breaking this down:
- **Base URL**: `https://api.fda.gov/drug/event.json` - This is the openFDA endpoint for adverse events
- **search parameter**: `patient.drug.generic_name:"aspirin"` - This tells the API to search for aspirin
- **limit parameter**: `100` - This limits results to 100 reports

## Installation

### Step 1: Set Up Python
Make sure you have Python 3.7+ installed. Check by running:
```bash
python --version
```

### Step 2: Create a Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs the `requests` library, which we use to call the API.

## How to Run the Code

```bash
python main.py
```

The program will:
1. Call the openFDA API
2. Extract adverse reactions
3. Count the top 5
4. Print results to your screen
5. Save results to `outputs/top_reactions.csv`
6. Save a summary to `outputs/summary.txt`

## How to Change the Drug Name

Open `main.py` and find this line near the top:
```python
DRUG_NAME = "aspirin"
```

Change `"aspirin"` to any drug you want. For example:
```python
DRUG_NAME = "ibuprofen"
```

Then run the script again. The API will search for that drug instead.

## Understanding the Output

### Screen Output
```
Searching for adverse reactions to: aspirin
API URL: https://api.fda.gov/drug/event.json?search=patient.drug.generic_name:"aspirin"&limit=100

Calling openFDA API...
Found 57 reports

Top 5 Adverse Reactions:
----------------------------------------
1. Nausea: 12 reports
2. Headache: 10 reports
3. Dizziness: 8 reports
4. Rash: 6 reports
5. Gastrointestinal Disorder: 5 reports
```

### outputs/top_reactions.csv
A CSV file with two columns:
```
Reaction,Count
Nausea,12
Headache,10
Dizziness,8
Rash,6
Gastrointestinal Disorder,5
```

### outputs/summary.txt
A detailed text report including:
- The drug searched
- The API endpoint used
- Number of reports found
- Top 5 reactions
- Important limitations of the data

## Key Code Concepts

**1. Building the API URL**
```python
api_url = f"https://api.fda.gov/drug/event.json?search=patient.drug.generic_name:\"{DRUG_NAME}\"&limit={api_limit}"
```
This shows exactly how the URL is constructed.

**2. Calling the API**
```python
response = requests.get(api_url, timeout=10)
```
`requests.get()` sends an HTTP request to the API and gets a response.

**3. Parsing JSON**
```python
data = response.json()
```
Converts the response text into a Python dictionary we can work with.

**4. Extracting Data**
```python
for report in data["results"]:
    if "reactions" in report:
        for reaction in report["reactions"]:
            reaction_term = reaction["reactionmeddrapt"]
```
This loops through the JSON structure to find adverse reaction terms.

**5. Counting with Counter**
```python
reaction_counts = Counter(all_reactions)
top_5_reactions = reaction_counts.most_common(5)
```
Uses Python's `Counter` to count occurrences and get the top 5.

## Important Limitations

This data comes from **spontaneous reports** submitted to the FDA. That means:
- **Not all reactions are reported** - especially mild ones
- **No causation proof** - just because a reaction was reported doesn't mean the drug caused it
- **Reporting bias** - serious reactions are more likely to be reported
- **Incomplete data** - some reports may be missing details
- **Not medical advice** - this is for learning purposes only

Always consult a healthcare professional about any health concerns.

## How to Upload to GitHub

### Step 1: Create a GitHub Account
Go to https://github.com and sign up for a free account.

### Step 2: Create a New Repository
1. Click the "+" icon and select "New repository"
2. Name it `openFDA-API-demo`
3. Leave it public
4. Click "Create repository"
5. Copy the repository URL (looks like `https://github.com/YOUR_USERNAME/openFDA-API-demo.git`)

### Step 3: Push Your Code to GitHub
Run these commands in your project folder:

```bash
git init
git add .
git commit -m "Initial openFDA API demo"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/openFDA-API-demo.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

### Verify
Go to your GitHub repository URL in a browser. You should see all your files there!

## Troubleshooting

**"ModuleNotFoundError: No module named 'requests'"**
- Run: `pip install -r requirements.txt`

**"No adverse event reports found"**
- The drug name might not be in the FDA database
- Try a common drug like "ibuprofen" or "acetaminophen"

**"Connection error"**
- Check your internet connection
- The openFDA API might be temporarily down

**CSV file not created**
- Make sure you ran the script successfully
- Check that the `outputs/` folder was created

## Next Steps for Learning

1. Try different drugs and compare results
2. Modify the code to search for other safety signals
3. Export results to other formats (JSON, Excel)
4. Create visualizations with matplotlib
5. Learn about the full openFDA API documentation: https://open.fda.gov/apis/

## Resources

- **openFDA Documentation**: https://open.fda.gov/
- **Python Requests Library**: https://requests.readthedocs.io/
- **Python Counter**: https://docs.python.org/3/library/collections.html#collections.Counter

## License

This project is public and free to use for educational purposes.

## Addional notes

  How to Know What Files You Need

  It depends on project type:

  Python Project

  project/
  ├── main.py (or app.py, script.py)
  ├── requirements.txt (dependencies)
  ├── README.md (documentation)
  ├── .gitignore
  └── outputs/ (optional, for results)

  Web Project (Node.js/JavaScript)

  project/
  ├── index.js (or app.js)
  ├── package.json (dependencies & metadata)
  ├── README.md
  ├── .gitignore
  └── src/ (source code folder)

  Data Science Project

  project/
  ├── notebook.ipynb (Jupyter notebook)
  ├── data/ (datasets)
  ├── requirements.txt
  ├── README.md
  └── .gitignore

  ---
  Essential Files (Almost Always)

  1. Code files (main.py, app.js, etc.)
  2. Dependencies file (requirements.txt, package.json)
  3. README.md - seriously, always add this
  4. .gitignore - prevents uploading secrets/garbage
  5. LICENSE (if open source) - says how people can use your code
