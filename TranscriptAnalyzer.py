from flask import Flask, request, render_template_string
import csv
import os
from groq import Groq

# Initialize Flask app
app = Flask(__name__)

# Initialize Groq client
client = Groq(api_key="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")


# HTML form for input
HTML_FORM = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Call Transcript Analyzer</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #dbeafe;
      margin: 0;
      padding: 0;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
    }
    .container {
      background: #fff3cd;
      padding: 30px 40px;
      border-radius: 12px;
      box-shadow: 0px 8px 20px rgba(0,0,0,0.1);
      max-width: 700px;
      width: 100%;
    }
    h2 {
      text-align: center;
      color: #333;
    }
    textarea {
      width: 100%;
      padding: 12px;
      border: 1px solid #ccc;
      border-radius: 8px;
      font-size: 14px;
      resize: vertical;
    }
    input[type="submit"] {
      margin-top: 15px;
      padding: 10px 20px;
      background: #007bff;
      border: none;
      border-radius: 8px;
      color: #fff;
      font-size: 16px;
      cursor: pointer;
      transition: 0.3s;
    }
    input[type="submit"]:hover {
      background: #0056b3;
    }
    .results {
      margin-top: 25px;
      padding: 15px;
      background: #f9fafc;
      border-left: 5px solid #007bff;
      border-radius: 8px;
    }
    .results h3 {
      margin-top: 0;
      color: #007bff;
    }
    .results p {
      margin: 8px 0;
      font-size: 15px;
      color: #444;
    }
    .results b {
      color: #000;
    }
  </style>
</head>
<body>
  <div class="container">
    <h2>📞 Customer Call Transcript Analyzer</h2>
    <form method="post">
      <textarea name="transcript" rows="6" placeholder="Paste transcript here..."></textarea><br>
      <input type="submit" value="Analyze">
    </form>
    {% if transcript %}
    <div class="results">
      <h3>Results:</h3>
      <p><b>Transcript:</b> {{ transcript }}</p>
      <p><b>Summary:</b> {{ summary }}</p>
      <p><b>Sentiment:</b> <b>{{ sentiment }}</b></p>
    </div>
    {% endif %}
  </div>
</body>
</html>
"""





# Function to analyze transcript using Groq
def analyze_transcript(transcript):
    prompt = f"""
    You are an assistant analyzing customer support calls.
    Transcript: {transcript}
    
    1. Summarize the conversation in 2-3 sentences.
    2. Identify the customer's sentiment (Positive, Neutral, or Negative).
    
    Respond in JSON format:
    {{
      "summary": "...",
      "sentiment": "..."
    }}
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # fast + lightweight
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    # Parse model response
    content = response.choices[0].message.content.strip()
    import json
    try:
        result = json.loads(content)
        return result["summary"], result["sentiment"]
    except:
        # fallback if model doesn't return JSON
        return "Could not summarize", "Unknown"

# Save to CSV
def save_to_csv(transcript, summary, sentiment, filename="call_analysis.csv"):
    file_exists = os.path.isfile(filename)
    with open(filename, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Transcript", "Summary", "Sentiment"])
        writer.writerow([transcript, summary, sentiment])

# Flask routes
@app.route("/", methods=["GET", "POST"])
def index():
    transcript = summary = sentiment = None
    if request.method == "POST":
        transcript = request.form.get("transcript", "")
        summary, sentiment = analyze_transcript(transcript)
        save_to_csv(transcript, summary, sentiment)
    return render_template_string(HTML_FORM,
                                  transcript=transcript,
                                  summary=summary,
                                  sentiment=sentiment)

if __name__ == "__main__":
    app.run(debug=True)


  

