# Education Regulation Impact Analyzer (ERIA) ⚖️

The **Education Regulation Impact Analyzer (ERIA)** is an AI-powered Streamlit dashboard designed to help students, institutions, and policymakers quickly understand and analyze Indian education regulations. 

By simply uploading a regulation PDF or pasting a URL, the application leverages large language models (via the Groq API) to extract key information and generate a comprehensive impact report.

## ✨ Features

- **Document Ingestion**: Seamlessly extract text from uploaded PDF files or live webpage URLs.
- **Executive Summary**: Simplifies complex legal jargon into an easy-to-understand plain English summary.
- **Classification**: Categorizes the regulation and identifies key topics/keywords.
- **Stakeholder Impact**: Evaluates whether the regulation has a positive, negative, or neutral impact on various groups (Students, Faculty, Colleges, Universities, etc.) and visualizes it using Plotly charts.
- **Implementation Timeline**: Forecasts short-term, medium-term, and long-term actions required by the regulation.
- **Risk Detection**: Scans the text for potential legal or operational risks and flags specific clauses.
- **Pros & Cons**: Extracts the institutional and student benefits versus the challenges.
- **PDF Export**: Generates a polished, downloadable PDF report containing the complete analysis.

## 🛠️ Prerequisites

- Python 3.9+
- A [Groq API Key](https://console.groq.com/)

## 🚀 Installation & Setup

1. **Clone or Download the Repository**
   Ensure you are in the project's root directory:
   ```bash
   cd Education_Regulation_Impact_Analyzer
   ```

2. **Set up the Environment Variables**
   The application requires a Groq API key to function. Create a `.env` file in the root directory of the project and add your key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

3. **Install Dependencies**
   Install the required Python packages using `pip`:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. Start the Streamlit application by running the following command in your terminal:
   ```bash
   streamlit run app.py
   ```

2. Open your web browser and navigate to the local URL provided in the terminal (usually `http://localhost:8501`).

3. Using the Sidebar:
   - **Upload a PDF**: Use the file uploader to provide a regulation document.
   - **Paste a URL**: Alternatively, paste a link to a regulation webpage.
   - Click **Analyze Document**.

4. Navigate through the tabs to explore the Summary, Stakeholders, Timeline, Risk, and Pros & Cons.

5. Click **Download Report PDF** at the bottom of the page to save a formalized report of the analysis.

## 📂 Project Structure

- `app.py`: The main Streamlit application script and UI configuration.
- `modules/`: Contains the core logic for the application.
  - `ingestion.py`: Handles text extraction from PDFs and URLs.
  - `gemini_client.py`: Manages the Groq API client configuration and requests.
  - `classifier.py`: Generates the summary and document classification.
  - `impact_analyzer.py`: Analyzes stakeholder impact and implementation timelines.
  - `risk_detector.py`: Evaluates risks and generates pros/cons.
  - `preprocessor.py`: Cleans and chunks large text inputs.
- `utils/`: Utility scripts, including `pdf_export.py` for generating the downloadable reports.
- `prompts/`: Text files containing the structured instructions (`[SYSTEM]` and `[USER]` tags) used to guide the LLM's responses.
- `fonts/`: Custom fonts (`NotoSerif`) used for formatting the generated PDF exports.
