<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body>

<h1>💰 Financial Intelligence Assistant (FinAssist AI)</h1>

<h2>📌 Overview</h2>
<p>
<b>FinAssist AI</b> is an AI-powered financial advisor built using <b>Streamlit</b> and 
<b>Google Gemini API</b>. It provides concise and practical guidance on personal finance topics 
like budgeting, savings, investments, loans, and taxation.
</p>

<p>
The assistant delivers <b>short, professional, and risk-aware responses</b> in real time.
</p>

<hr>

<h2>🚀 Features</h2>
<ul>
    <li>💬 Chat-based financial assistant</li>
    <li>📊 Guidance on budgeting, savings, investments, loans, and taxation</li>
    <li>⚡ Fast responses using <b>Gemini 2.5 Flash</b></li>
    <li>🧠 Context-aware conversation using session state</li>
    <li>🎯 Concise answers (2–3 sentences)</li>
    <li>⚠️ Includes risk awareness in financial advice</li>
</ul>

<hr>

<h2>🛠️ Tech Stack</h2>
<ul>
    <li><b>Frontend/UI:</b> Streamlit</li>
    <li><b>Backend:</b> Python</li>
    <li><b>AI Model:</b> Google Gemini (gemini-2.5-flash)</li>
    <li><b>Environment:</b> dotenv</li>
</ul>

<hr>

<h2>📂 Project Structure</h2>
<pre>
project.py        # Main Streamlit application
.env              # API keys (not included)
README.html       # Documentation
</pre>

<hr>

<h2>⚙️ Setup Instructions</h2>

<h3>1️⃣ Clone Repository</h3>
<pre>
git clone https://github.com/your-username/financial-intelligence-assistant.git
cd financial-intelligence-assistant
</pre>

<h3>2️⃣ Create Virtual Environment (Optional)</h3>
<pre>
python -m venv venv
source venv/bin/activate   (Mac/Linux)
venv\Scripts\activate      (Windows)
</pre>

<h3>3️⃣ Install Dependencies</h3>
<pre>
pip install streamlit python-dotenv google-generativeai
</pre>

<h3>4️⃣ Add API Key</h3>
<pre>
gemini_key=YOUR_GOOGLE_API_KEY
</pre>

<hr>

<h2>▶️ Run the Application</h2>
<pre>
streamlit run project.py
</pre>

<hr>

<h2>💡 How It Works</h2>
<ul>
    <li>Initializes Gemini chat session with a financial advisor prompt</li>
    <li>User queries are sent to the model</li>
    <li>Returns concise, professional responses</li>
    <li>Maintains chat history using Streamlit session state</li>
</ul>

<hr>

<h2>🧠 System Prompt Rules</h2>
<ul>
    <li>Respond in 2–3 sentences</li>
    <li>Maintain professional tone</li>
    <li>Avoid guaranteed claims</li>
    <li>Include investment risks</li>
</ul>

<hr>

<h2>📸 Demo</h2>
<p>Add your deployment link here</p>

<hr>

<h2>🔮 Future Enhancements</h2>
<ul>
    <li>📈 Portfolio tracking</li>
    <li>🏦 Loan eligibility calculator</li>
    <li>📊 Expense dashboard</li>
    <li>🌍 Multi-language support</li>
</ul>

<hr>

<h2>🤝 Contributing</h2>
<p>Contributions are welcome! Fork the repo and submit a pull request.</p>


<hr>

<h2>👨‍💻 Author</h2>
<p>
<b>Manikanta Pulugala</b><br>
</p>

</body>
</html>
