# 🧠 Cognitive-Style Adaptive Quiz Generator

**AI that doesn't just test what you know — it tests how you think.**

A novel AI-powered quiz generation system that adapts questions to match your cognitive learning style. Upload documents and get personalized quizzes tailored to how you learn best.

## 🎯 Key Innovation

Unlike traditional quiz generators that create the same questions for everyone, this system:

- **Profiles learners** using cognitive psychology principles
- **Adapts question design** to match individual thinking patterns  
- **Personalizes assessments** based on how you process information
- **Evaluates cognitive alignment** to ensure style-matched questions

## Features

- 📄 Upload PDF, DOCX, or TXT files
- 🧠 **Cognitive style detection** (Analytical, Verbal, Visual, Creative)
- 🎯 **Adaptive question generation** tailored to learning preferences
- ✅ Instant grading and feedback
- 📊 Quality metrics (BLEU/ROUGE + Cognitive Alignment Score)
- 💾 Export results to CSV
- 🤖 Powered by Google Gemini 2.0 Flash

## 🧩 Cognitive Learning Styles

### 🧠 Analytical/Logical

Prefers step-by-step reasoning, cause-effect relationships, and logical deduction.

- Question style: "Why does X cause Y?" or "What is the logical sequence..."

### 📝 Verbal/Linguistic

Learns best through words, definitions, and text-based comprehension.

- Question style: "Define the term..." or "Explain the meaning of..."

### 👁️ Visual/Spatial

Prefers spatial reasoning, patterns, and structured thinking about relationships.

- Question style: "What is the structure of..." or "How are components related..." or "What is the hierarchy of..."

### 💡 Intuitive/Creative

Enjoys scenario-based thinking, hypothetical situations, and open-ended problems.

- Question style: "What would happen if..." or "How could you apply this concept..."

## Quick Start

### 🚀 Option 1: Use Live Deployed Version

Visit the live app (once deployed): `https://your-app.streamlit.app`

No installation needed - just use it directly in your browser!

### 💻 Option 2: Run Locally

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Add your API key**
   
   Create a `.env` file or `.streamlit/secrets.toml`:

   ```env
   GEMINI_API_KEY=your_key_here
   ```

   Get your key at [Google AI Studio](https://aistudio.google.com/app/apikey)

3. **Run the app**

   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   
   Go to `http://localhost:8501`

### ☁️ Option 3: Deploy Your Own

Want to deploy your own instance? See **[DEPLOYMENT.md](DEPLOYMENT.md)** for complete instructions on deploying to Streamlit Cloud.

## How to Use

1. **Identify your cognitive style** (in sidebar):
   - Take the 4-question diagnostic quiz, OR
   - Manually select your learning preference

2. Upload a document (PDF/DOCX/TXT)

3. Choose number of questions (5-30)

4. Click "Generate Quiz" - questions will be adapted to your style

5. Answer the questions and submit

6. View results with cognitive alignment metrics

7. Download results as CSV

## 📊 Understanding Metrics

**Cognitive Alignment Score**: How well questions match your learning style

- 0.7+ = Excellent match
- 0.5+ = Good match  
- 0.3+ = Fair match

**BLEU Score**: Measures question quality (0.3+ = Good, 0.5+ = Excellent)

**ROUGE Score**: Evaluates content relevance (0.4+ = Good, 0.6+ = Excellent)

## 💡 Research Novelty

This project introduces a **Cognitive-Style Adaptive Generative AI Framework** that:

1. **Integrates AI + Psychology**: First system to personalize quiz generation based on cognitive learning styles
2. **Dynamic Prompt Conditioning**: Adapts AI prompts based on cognitive categories to generate different question styles from the same content
3. **Automatic Learner Profiling**: Uses diagnostic analytics to infer cognitive style
4. **Hybrid Evaluation**: Introduces Cognitive Alignment Score alongside traditional NLP metrics
5. **Pedagogically Sound**: Shifts from "one-size-fits-all" to "cognition-aware" assessment

### What Makes It Different

| Traditional Systems | This System |
|---------------------|-------------|
| Same quiz for all users | Customizes per cognitive style |
| Focus on difficulty only | Focus on *how* people learn |
| Text-only output | Style-adapted questions |
| Linguistic quality only | Cognitive fit + engagement |
| Static output | Adaptive personalization |

## Requirements

- Python 3.10+
- Google Gemini API key
- Internet connection

## Troubleshooting

**API key error**: Check your `.env` file has the correct key

**Import errors**: Run `pip install -r requirements.txt`

**Quiz generation fails**: Check internet connection or try a smaller file

## Tech Stack

- Streamlit (UI)
- Google Gemini 2.0 Flash (AI)
- PyMuPDF (PDF extraction)
- python-docx (Word documents)
- HuggingFace Evaluate (Metrics)
- Cognitive Psychology (Learning styles framework)

## 📚 Publication Potential

This work is suitable for submission to:

- IEEE Transactions on Learning Technologies
- Computers & Education (Elsevier)
- AI in Education (Springer)

**Research Contribution**: First implementation of cognitive-style adaptive quiz generation using LLMs, establishing a new paradigm of personalized, cognition-aware AI assessments.
