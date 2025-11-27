import streamlit as st
from quiz_api import generate_quiz_from_text
from utils import extract_text_from_pdf, extract_text_from_docx, save_feedback_csv
from evaluator import compute_metrics, format_metrics
from cognitive_styles import (
    COGNITIVE_STYLES, DIAGNOSTIC_QUIZ, 
    detect_cognitive_style, get_style_info,
    calculate_cognitive_alignment
)
import os
from dotenv import load_dotenv
import pandas as pd

# Load environment variables
# Priority: Streamlit secrets (cloud) > .env (local) > .env.example (fallback)
base_dir = os.path.dirname(__file__)

# For local development
load_dotenv(os.path.join(base_dir, '.env'))
if not os.getenv('GEMINI_API_KEY'):
    load_dotenv(os.path.join(base_dir, '.env.example'))

# Override with Streamlit secrets if available (for cloud deployment)
if hasattr(st, 'secrets'):
    try:
        if 'GEMINI_API_KEY' in st.secrets:
            os.environ['GEMINI_API_KEY'] = st.secrets['GEMINI_API_KEY']
        if 'OPENAI_API_KEY' in st.secrets:
            os.environ['OPENAI_API_KEY'] = st.secrets['OPENAI_API_KEY']
    except Exception:
        pass  # Secrets not configured, will use .env

st.set_page_config(page_title="Cognitive-Style Adaptive Quiz Generator", layout="wide")

st.title("🧠 Cognitive-Style Adaptive Quiz Generator")
st.markdown("*AI that doesn't just test what you know — it tests how you think.*")

with st.sidebar:
    st.header("⚙️ Settings")
    num_questions = st.slider("Number of questions", min_value=5, max_value=30, value=10)
    
    st.divider()
    st.header("🧠 Cognitive Style")
    
    # Initialize session state for cognitive style
    if 'cognitive_style' not in st.session_state:
        st.session_state['cognitive_style'] = None
    if 'show_diagnostic' not in st.session_state:
        st.session_state['show_diagnostic'] = False
    
    # Style selection method
    style_method = st.radio(
        "How would you like to set your learning style?",
        ["Take Diagnostic Quiz", "Manual Selection"],
        key="style_method"
    )
    
    if style_method == "Manual Selection":
        st.session_state['show_diagnostic'] = False
        # Manual style selection
        style_options = {f"{v['icon']} {v['name']}": k for k, v in COGNITIVE_STYLES.items()}
        selected_style_name = st.selectbox(
            "Select your cognitive style:",
            options=list(style_options.keys()),
            key="manual_style"
        )
        st.session_state['cognitive_style'] = style_options[selected_style_name]
        
        # Show description
        style_info = get_style_info(st.session_state['cognitive_style'])
        st.info(f"**{style_info['name']}**: {style_info['description']}")
    
    else:
        # Diagnostic quiz option
        if st.button("Start Diagnostic Quiz"):
            st.session_state['show_diagnostic'] = True
            st.session_state['diagnostic_answers'] = []
        
        if st.session_state['cognitive_style']:
            style_info = get_style_info(st.session_state['cognitive_style'])
            st.success(f"Current style: {style_info['icon']} **{style_info['name']}**")
            if st.button("Retake Diagnostic"):
                st.session_state['show_diagnostic'] = True
                st.session_state['diagnostic_answers'] = []

# Show diagnostic quiz if activated
if st.session_state.get('show_diagnostic', False):
    st.header("🧠 Cognitive Style Diagnostic Quiz")
    st.markdown("Answer these 4 questions to identify your learning style:")
    
    diagnostic_answers = []
    for i, q in enumerate(DIAGNOSTIC_QUIZ, start=1):
        st.markdown(f"**{i}. {q['question']}**")
        answer = st.radio(
            f"Select answer for question {i}:",
            options=[f"{k}: {v}" for k, v in q['options'].items()],
            key=f"diagnostic_q{i}"
        )
        diagnostic_answers.append(answer[0])  # Extract letter (A, B, C, D)
    
    if st.button("Submit Diagnostic Quiz"):
        detected_style = detect_cognitive_style(diagnostic_answers)
        st.session_state['cognitive_style'] = detected_style
        st.session_state['show_diagnostic'] = False
        
        style_info = get_style_info(detected_style)
        st.success(f"✅ Your cognitive style: {style_info['icon']} **{style_info['name']}**")
        st.info(style_info['description'])
        st.balloons()
        st.rerun()

# Fixed settings (not shown in UI)
provider = "gemini"
model_temp = 0.3
api_key = None

uploaded_file = st.file_uploader("Upload a textbook (PDF, DOCX, or TXT file)", type=["pdf","txt","docx"])
input_topic = st.text_area("Or paste/provide topic/text (optional)", height=150)

extracted_text = ""
if uploaded_file is not None:
    if uploaded_file.type == "application/pdf":
        extracted_text = extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        extracted_text = extract_text_from_docx(uploaded_file)
    else:
        extracted_text = uploaded_file.getvalue().decode(errors='ignore')
    st.subheader("Extracted Text (preview)")
    st.text_area("Preview", extracted_text[:10000], height=200)
elif input_topic.strip():
    extracted_text = input_topic

if st.button("Generate Quiz"):
    if not extracted_text.strip():
        st.error("Please upload a file or enter text/topic to generate quiz.")
    elif not st.session_state.get('cognitive_style'):
        st.error("⚠️ Please select or detect your cognitive style first (see sidebar).")
    else:
        cognitive_style = st.session_state['cognitive_style']
        style_info = get_style_info(cognitive_style)
        
        with st.spinner(f"Generating {style_info['icon']} {style_info['name']} style quiz..."):
            try:
                quiz = generate_quiz_from_text(
                    text=extracted_text,
                    num_questions=num_questions,
                    provider=provider,
                    temperature=float(model_temp),
                    api_key=(api_key or None),
                    cognitive_style=cognitive_style
                )
                # Store in session state to persist across reruns
                st.session_state['quiz'] = quiz
                st.session_state['user_answers'] = {}
                
                # Show whether we used API or fallback
                if quiz and any('placeholder' in str(q.get('explanation','')).lower() or 'auto-generated' in str(q.get('explanation','')).lower() for q in quiz):
                    st.warning("⚠️ Using offline fallback mode. For AI-generated questions, ensure your API key is valid and the SDK is installed.")
                else:
                    st.success(f"✅ Generated {len(quiz)} questions using {provider.upper()} API")
                    st.info(f"📊 Adapted for {style_info['icon']} **{style_info['name']}** learning style")
            except Exception as e:
                st.error(f"Error generating quiz: {str(e)}")
                st.exception(e)
                st.session_state['quiz'] = []

# Display quiz if it exists in session state
if 'quiz' in st.session_state and st.session_state['quiz']:
            quiz = st.session_state['quiz']
            st.success(f"Generated {len(quiz)} questions")
            # Interactive quiz
            st.subheader("Take the Quiz")
            
            # Initialize user_answers in session state if not present
            if 'user_answers' not in st.session_state:
                st.session_state['user_answers'] = {}
            
            user_answers = {}
            for i, q in enumerate(quiz, start=1):
                st.markdown(f"**Q{i}. {q['question']}**  ")
                st.markdown(f"*Difficulty: {q.get('difficulty', 'N/A')}*")
                options = q.get('options', {})
                choices = [f"A: {options.get('A','')}", f"B: {options.get('B','')}", f"C: {options.get('C','')}", f"D: {options.get('D','')}"]
                user_answers[i] = st.radio(f"Select answer for Q{i}", choices, key=f"q{i}")

            if st.button("Submit Answers"):
                # grade
                correct = 0
                results = []
                for i, q in enumerate(quiz, start=1):
                    chosen = user_answers[i][0]
                    correct_ans = q.get('correct_answer', '').strip()
                    is_correct = (chosen.upper() == correct_ans.upper())
                    if is_correct:
                        correct += 1
                    
                    # Get full option text instead of just the letter
                    options = q.get('options', {})
                    chosen_text = options.get(chosen, '')
                    correct_text = options.get(correct_ans, '')
                    
                    results.append({
                        'index': i,
                        'question': q['question'],
                        'chosen': f"{chosen}: {chosen_text}",  # Full text instead of just letter
                        'correct': f"{correct_ans}: {correct_text}",  # Full text instead of just letter
                        'is_correct': is_correct,
                        'explanation': q.get('explanation',''),
                        'difficulty': q.get('difficulty','')
                    })

                st.metric("Score", f"{correct} / {len(quiz)}")
                df_results = pd.DataFrame(results)
                st.subheader("Detailed Results")
                for r in results:
                    if r['is_correct']:
                        st.markdown(f":white_check_mark: **Q{r['index']}** — {r['question']} — Correct (Answer: {r['correct']})")
                    else:
                        st.markdown(f":x: **Q{r['index']}** — {r['question']} — Incorrect (Your: {r['chosen']} | Correct: {r['correct']})")
                    st.info(r['explanation'])

                # Evaluation metrics
                refs = [q.get('explanation','') for q in quiz]
                preds = [r['explanation'] for r in results]
                metrics = compute_metrics(refs, preds)
                
                st.subheader("📊 Evaluation Metrics")
                
                # Cognitive Alignment Score
                if st.session_state.get('cognitive_style'):
                    cognitive_style = st.session_state['cognitive_style']
                    style_info = get_style_info(cognitive_style)
                    
                    # Calculate alignment for each question
                    alignment_scores = [
                        calculate_cognitive_alignment(q['question'], cognitive_style) 
                        for q in quiz
                    ]
                    avg_alignment = sum(alignment_scores) / len(alignment_scores) if alignment_scores else 0.0
                    
                    st.metric(
                        label=f"{style_info['icon']} Cognitive Alignment Score",
                        value=f"{avg_alignment:.3f}",
                        help=f"Measures how well questions match your {style_info['name']} learning style (0.0 = poor, 1.0 = perfect)"
                    )
                    
                    if avg_alignment >= 0.7:
                        st.success(f"✅ Excellent - Questions highly aligned with {style_info['name']} style")
                    elif avg_alignment >= 0.5:
                        st.info(f"✓ Good - Questions reasonably match {style_info['name']} style")
                    elif avg_alignment >= 0.3:
                        st.warning(f"⚠️ Fair - Some alignment with {style_info['name']} style")
                    else:
                        st.error(f"❌ Poor - Questions don't match {style_info['name']} style well")
                    
                    st.divider()
                
                # Display BLEU score
                if 'bleu' in metrics and 'score' in metrics['bleu']:
                    bleu_score = metrics['bleu']['score']
                    st.metric(
                        label="BLEU Score",
                        value=f"{bleu_score:.3f}",
                        help="Measures how precisely the AI used phrases from the source text (0.0 = poor, 1.0 = perfect)"
                    )
                    
                    # Interpretation
                    if bleu_score >= 0.7:
                        st.success("✅ Excellent - Questions closely match source material")
                    elif bleu_score >= 0.5:
                        st.info("✓ Good - Questions use appropriate terminology")
                    elif bleu_score >= 0.3:
                        st.warning("⚠️ Fair - Some deviation from source vocabulary")
                    else:
                        st.error("❌ Poor - Questions may not be grounded in source")
                
                # Display ROUGE scores
                if 'rouge' in metrics:
                    rouge_data = metrics['rouge']
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        if 'rouge1' in rouge_data:
                            st.metric(
                                label="ROUGE-1",
                                value=f"{rouge_data['rouge1']:.3f}",
                                help="Coverage of important words (unigrams)"
                            )
                    
                    with col2:
                        if 'rouge2' in rouge_data:
                            st.metric(
                                label="ROUGE-2", 
                                value=f"{rouge_data['rouge2']:.3f}",
                                help="Coverage of key phrases (bigrams)"
                            )
                    
                    with col3:
                        if 'rougeL' in rouge_data:
                            st.metric(
                                label="ROUGE-L",
                                value=f"{rouge_data['rougeL']:.3f}",
                                help="Longest common sequence match"
                            )
                    
                    # Overall ROUGE interpretation
                    avg_rouge = (rouge_data.get('rouge1', 0) + rouge_data.get('rouge2', 0) + rouge_data.get('rougeL', 0)) / 3
                    if avg_rouge >= 0.7:
                        st.success("✅ Excellent coverage - All key concepts mentioned")
                    elif avg_rouge >= 0.5:
                        st.info("✓ Good coverage - Most important information included")
                    elif avg_rouge >= 0.3:
                        st.warning("⚠️ Fair coverage - Some key points missing")
                    else:
                        st.error("❌ Poor coverage - Important information missing")
                
                # Show note if using fallback metrics
                if 'note' in metrics:
                    st.info(f"ℹ️ {metrics['note']}")

                # Download report
                st.download_button("Download Results CSV", df_results.to_csv(index=False), file_name="quiz_results.csv")
