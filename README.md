# Customer Call Transcript Analyzer

A simple Flask web application that uses the Groq API to summarize customer-support call transcripts and identify the customer's sentiment as **Positive**, **Neutral**, or **Negative**. Each analysis is displayed in the browser and saved to a CSV file.

## What this project does

You paste a written customer-call transcript into the web page and select **Analyze**. The application:

1. Receives the transcript through a Flask form.
2. Sends the text and an analysis prompt to a Groq language model.
3. Requests a short summary (2–3 sentences) and one sentiment label.
4. Displays the transcript, summary, and sentiment in the browser.
5. Appends the result to `call_analysis.csv` for later review.

This project uses a large language model through an API. It does **not** train a machine-learning model or classify calls using a locally trained model.

## Main features

- Summarizes a customer conversation in 2–3 sentences.
- Labels sentiment as Positive, Neutral, or Negative.
- Shows the result on the same web page.
- Saves each analysis to a CSV file.
- Includes sample positive, neutral, and negative transcripts in `Script.txt`.

## Technologies used

- **Python** – application logic.
- **Flask** – local web application and form handling.
- **Groq API** – sends the transcript to a hosted language model and receives the analysis.
- **HTML and CSS** – the input form and results page (defined inside `TranscriptAnalyzer.py`).
- **CSV** – stores analysis history in `call_analysis.csv`.

## Project files

```text
TranscriptAnalyzer/
├── TranscriptAnalyzer.py   # Flask app, web form, Groq request, and CSV saving
├── Script.txt              # Sample customer-call transcripts
├── call_analysis.csv       # Saved transcript, summary, and sentiment records
└── README.md               # Project documentation
```

`call_analysis.csv` is both the sample output file included in the repository and the file to which new results are appended. If the file does not exist, the application creates it and writes the column headings.

## Important setup before running

**Security:** The current repository contains a Groq API key in `TranscriptAnalyzer.py` and `Script.txt`. Treat that key as exposed. Revoke it in the Groq Console and create a new key. Do not reuse the exposed key, publish a new key, or paste a key into this README. Remove the key from both files. Deleting it in a new commit does not remove it from the repository's earlier Git history.

**Model compatibility:** The source code currently names `llama-3.1-8b-instant`. Groq announced that this model would shut down on **August 16, 2026**. Use the currently documented replacement `openai/gpt-oss-20b` instead.

Before starting the app, make these two changes in `TranscriptAnalyzer.py`:

1. Replace the hard-coded Groq client initialization with:

   ```python
   client = Groq(api_key=os.getenv("GROQ_API_KEY"))
   ```

   The file already imports `os`.

2. In `analyze_transcript()`, change the model argument to:

   ```python
   model="openai/gpt-oss-20b"
   ```

Also remove the API-key line from `Script.txt`, keeping only the sample transcripts. Never commit API keys or other secrets to GitHub.

## Installation and setup (Windows / VS Code)

### 1. Download the project

Open a terminal and clone the repository:

```bash
git clone https://github.com/PrajeetDesai/TranscriptAnalyzer.git
cd TranscriptAnalyzer
```

You can also download the repository as a ZIP from GitHub and open the extracted folder in VS Code.

### 2. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

### 3. Install the required packages

```bash
python -m pip install --upgrade pip
pip install Flask groq
```

### 4. Set your new Groq API key

In the same PowerShell terminal that you will use to run the app, set the environment variable:

```powershell
$env:GROQ_API_KEY="YOUR_NEW_GROQ_API_KEY"
```

Replace the placeholder with your newly generated key. This sets the key for the current terminal session; do not add the actual key to a Python file or commit it to GitHub.

### 5. Run the application

Make sure the two code changes in **Important setup before running** are complete, then run:

```bash
python TranscriptAnalyzer.py
```

Open this address in your browser:

```text
http://127.0.0.1:5000
```

The Flask development server runs in the terminal. Keep that terminal open while using the app. Press **Ctrl + C** in the terminal to stop it.

## How to use the application

1. Open `http://127.0.0.1:5000` in your browser.
2. Copy a written customer-support conversation from `Script.txt` or enter your own sample transcript.
3. Paste the transcript into the text box.
4. Select **Analyze**.
5. Review the transcript, generated summary, and sentiment shown on the page.
6. Open `call_analysis.csv` in Excel or another spreadsheet application to review saved results.

Each submission is added as a new row. The CSV columns are:

| Column | Description |
|---|---|
| `Transcript` | Text entered by the user. |
| `Summary` | Summary generated by the Groq model. |
| `Sentiment` | Positive, Neutral, Negative, or the fallback value `Unknown`. |

## How the code works

### 1. Flask web page

`TranscriptAnalyzer.py` defines a small HTML form with a text area and an **Analyze** button. The HTML and CSS are stored directly in the Python file; a separate templates folder is not required by the current code.

### 2. Transcript analysis

When the form is submitted, `analyze_transcript()` builds a prompt asking the Groq model to return JSON containing `summary` and `sentiment`. The application reads the model response and attempts to parse it as JSON. If parsing fails, the current code returns `Could not summarize` and `Unknown`.

### 3. Saving results

`save_to_csv()` opens `call_analysis.csv` in append mode. It writes the column headings if the file is new, then adds the transcript, summary, and sentiment as a new row.

### 4. Showing the result

The Flask route sends the submitted transcript and analysis back to the same page, where the result is displayed below the form.

## Sample testing

`Script.txt` contains sample conversations intended to represent:

- **Positive:** the customer is happy with the order, packaging, and service.
- **Neutral:** the customer asks for delivery information.
- **Negative:** the customer reports a failed payment and missing confirmation.

Use these examples to test the three sentiment categories after removing the exposed key from `Script.txt`.

## Important notes and limitations

- The application accepts **written transcripts only**. It does not record calls or convert audio into text.
- The transcript is sent to Groq for processing, so do not submit confidential or personally identifiable customer information unless you have permission and the required privacy approval.
- Summaries and sentiment labels are AI-generated and may be incorrect. Review important results before making customer-service decisions.
- The application currently uses a CSV file, not a database or user-login system.
- The current code has limited error handling. API, network, or invalid-key errors may prevent an analysis from completing.
- `app.run(debug=True)` is for local development only. Do not use Flask's development server as a production deployment server.

## Troubleshooting

| Problem | What to check |
|---|---|
| `ModuleNotFoundError` | Activate `.venv` and run `pip install Flask groq`. |
| Missing or invalid API key | Set `GROQ_API_KEY` in the active terminal and verify that the new key is valid. |
| Model not found or unavailable | Confirm that `TranscriptAnalyzer.py` uses `openai/gpt-oss-20b` and check Groq's current model list. |
| Port 5000 is already in use | Stop the other local application using port 5000, then start this app again. |
| CSV file is not updated | Check that the project folder is writable and that the Flask terminal did not show an error. |

## Useful documentation

- [Flask Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) – basics of creating and running a Flask app.
- [Flask Development Server](https://flask.palletsprojects.com/en/stable/server/) – local development server guidance.
- [Groq API Quickstart](https://console.groq.com/docs/quickstart) – installing the Python library and configuring the API key.
- [Groq GPT-OSS 20B model](https://console.groq.com/docs/model/openai/gpt-oss-20b) – current replacement model details.
- [Groq Model Deprecations](https://console.groq.com/docs/deprecations) – model retirement information.
- [Groq Security Onboarding](https://console.groq.com/docs/production-readiness/security-onboarding) – API key protection and key rotation guidance.

---

**Note:** This README describes the files currently present in the repository. The API-key cleanup and model update described above must be applied to `TranscriptAnalyzer.py` and `Script.txt` before the documented run steps will work reliably.
