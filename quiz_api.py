import os
import json
from dotenv import load_dotenv
from cognitive_styles import get_style_prompt_instructions, get_style_info
load_dotenv()

def _parse_api_response(text):
    # Try to parse JSON from the model's response robustly
    try:
        return json.loads(text)
    except Exception as e:
        # fallback: try to extract JSON array or object
        # First try array format
        start_arr = text.find('[')
        end_arr = text.rfind(']')
        if start_arr != -1 and end_arr != -1:
            try:
                return json.loads(text[start_arr:end_arr+1])
            except Exception:
                pass
        
        # Then try object format
        start_obj = text.find('{')
        end_obj = text.rfind('}')
        if start_obj != -1 and end_obj != -1:
            try:
                return json.loads(text[start_obj:end_obj+1])
            except Exception:
                pass
        
        # Print debug info to help diagnose
        print("\n=== DEBUG: Unable to parse model response ===")
        print(f"Response length: {len(text)} characters")
        print(f"First 500 chars: {text[:500]}")
        print(f"Last 200 chars: {text[-200:]}")
        print("============================================\n")
    raise ValueError('Unable to parse JSON from model response')

def generate_quiz_from_text(text, num_questions=10, provider='openai', temperature=0.2, api_key=None, cognitive_style='verbal'):
    """Generate MCQs from provided text using the selected provider with cognitive style adaptation.

    This function supports 'openai' and 'gemini' providers. It returns a list
    of question dicts with fields: question, options (A-D), correct_answer, explanation, difficulty.
    
    Args:
        text: Source text for quiz generation
        num_questions: Number of questions to generate
        provider: AI provider ('openai' or 'gemini')
        temperature: Generation temperature (0.0-1.0)
        api_key: Optional API key override
        cognitive_style: Learning style ('analytical', 'verbal', 'visual', 'creative')
    """
    # Get cognitive style-specific prompt instructions
    style_instructions = get_style_prompt_instructions(cognitive_style)
    
    # Enhanced prompt with clear JSON structure requirements and cognitive adaptation
    prompt = f"""You are an expert educational quiz generator specializing in {cognitive_style.upper()} learning style. Analyze the following text carefully and create {num_questions} high-quality multiple-choice questions.

{style_instructions}

CRITICAL COGNITIVE STYLE REQUIREMENTS:
1. EVERY question MUST use the {cognitive_style} style keywords and patterns shown above
2. Question phrasing MUST match {cognitive_style} thinking patterns exactly
3. For {cognitive_style} learners, questions should feel natural and intuitive
4. Use the example question formats provided in the style guide above

CRITICAL ANSWER DISTRIBUTION REQUIREMENTS:
1. YOU MUST distribute correct answers across A, B, C, and D as evenly as possible
2. DO NOT favor any particular option (A, B, C, or D) - maintain balance
3. Vary the correct answer positions randomly across the questions
4. Aim for approximately 25% of questions having each letter as the correct answer
5. Ensure the correct option contains factually accurate information from the source text

OTHER REQUIREMENTS:
1. Questions MUST be directly answerable from the provided text
2. All 4 options must be plausible - avoid obviously wrong answers
3. Correct answer must be clearly supported by the text
4. Distractors should be related to the topic but clearly incorrect

For each question provide:
- A question using {cognitive_style} style language (use keywords: {', '.join(get_style_info(cognitive_style)['keywords'][:4])})
- Four distinct options (A, B, C, D) that are all plausible
- The correct answer letter following the rotation pattern above
- An explanation citing the relevant part of the source text
- Difficulty level: Easy (basic recall), Medium (understanding), or Hard (analysis/application)

OUTPUT FORMAT - Return ONLY a valid JSON array:
[
  {{
    "question": "Why does photosynthesis require sunlight?",
    "options": {{
      "A": "Light energy is converted to chemical energy in glucose",
      "B": "Sunlight heats the chloroplasts",
      "C": "Plants need vitamin D from sunlight",
      "D": "Light breaks down carbon dioxide directly"
    }},
    "correct_answer": "A",
    "explanation": "The text states: 'Light energy is captured and converted to chemical energy stored in glucose.'",
    "difficulty": "Medium"
  }}
]

SOURCE TEXT:
{text[:30000]}

Generate {num_questions} questions using {cognitive_style} style with correct answers following the A-B-C-D rotation pattern:"""

    # Choose provider and attempt to call the API. If any error occurs (missing package, missing key,
    # or runtime API error), fall back to a safe dummy generator so the app remains usable offline.
    try:
        if provider == 'openai':
            return _generate_with_openai(prompt, temperature=temperature, api_key=api_key)
        elif provider == 'gemini':
            return _generate_with_gemini(prompt, temperature=temperature, api_key=api_key)
        else:
            raise ValueError('Unknown provider')
    except Exception as e:
        # Log the error for debugging
        import traceback
        print(f"API generation failed: {e}")
        traceback.print_exc()
        # Fallback: create simple dummy MCQs from the source text for development/demo purposes
        return _dummy_quiz(text, num_questions)


def _generate_with_openai(prompt, temperature=0.2, api_key=None):
    try:
        import openai
    except Exception as e:
        raise RuntimeError('openai package is required for OpenAI provider')

    key = api_key or os.getenv('OPENAI_API_KEY')
    if not key:
        raise RuntimeError('OpenAI API key not provided')
    openai.api_key = key

    resp = openai.ChatCompletion.create(
        model='gpt-4o-mini' if hasattr(openai, 'gpt') else 'gpt-4o',
        messages=[{"role":"user","content":prompt}],
        temperature=temperature,
        max_tokens=2000,
    )
    text = resp['choices'][0]['message']['content']
    data = _parse_api_response(text)
    # Ensure structure
    return _normalize_questions(data)


def _generate_with_gemini(prompt, temperature=0.2, api_key=None):
    try:
        import google.generativeai as genai
    except Exception:
        raise RuntimeError('google-generativeai package is required for Gemini provider')

    key = api_key or os.getenv('GEMINI_API_KEY')
    if not key:
        raise RuntimeError('Gemini API key not provided')
    genai.configure(api_key=key)

    # Use the current Gemini API properly with GenerativeModel
    # Use gemini-2.5-flash which is available and supports generateContent
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # Enhance prompt to ensure JSON output
    enhanced_prompt = prompt + "\n\nIMPORTANT: Return ONLY a valid JSON array. Do not include any markdown formatting or explanations. Just the raw JSON array."
    
    resp = model.generate_content(
        enhanced_prompt,
        generation_config=genai.types.GenerationConfig(
            response_mime_type="application/json",
            temperature=temperature,
            max_output_tokens=8192,  # Increased from 4000 to prevent truncation
        )
    )
    
    text = resp.text
    # Strip markdown code fences if present
    text = text.strip()
    if text.startswith('```json'):
        text = text[7:]
    if text.startswith('```'):
        text = text[3:]
    if text.endswith('```'):
        text = text[:-3]
    text = text.strip()
    
    data = _parse_api_response(text)
    normalized = _normalize_questions(data)
    # Apply answer redistribution to fix any bias
    return _redistribute_correct_answers(normalized)


def _redistribute_correct_answers(questions):
    """Post-process questions to ensure balanced answer distribution with randomization."""
    import random
    
    if not questions:
        return questions
    
    # Count current distribution
    answer_counts = {'A': 0, 'B': 0, 'C': 0, 'D': 0}
    for q in questions:
        ans = q.get('correct_answer', '').upper().strip()
        if ans in answer_counts:
            answer_counts[ans] += 1
    
    # Check if distribution is heavily biased (one option > 50%)
    total = len(questions)
    max_count = max(answer_counts.values())
    
    if max_count > total * 0.5:  # More than 50% on one option
        # Create a randomized target distribution
        target_per_option = total // 4
        extra = total % 4
        
        # Build a list of target answers for each question
        target_answers = []
        for letter in ['A', 'B', 'C', 'D']:
            count = target_per_option + (1 if len(target_answers) < extra else 0)
            target_answers.extend([letter] * count)
        
        # Shuffle the target answers randomly
        random.shuffle(target_answers)
        
        # Redistribute answers to match shuffled targets
        for i, q in enumerate(questions):
            if i >= len(target_answers):
                break
                
            desired_answer = target_answers[i]
            current_answer = q.get('correct_answer', '').upper().strip()
            
            if current_answer != desired_answer and desired_answer in q.get('options', {}):
                # Swap the correct answer content
                options = q['options']
                if current_answer in options and desired_answer in options:
                    # Swap the text between current correct and desired position
                    options[current_answer], options[desired_answer] = options[desired_answer], options[current_answer]
                    q['correct_answer'] = desired_answer
    
    return questions

def _normalize_questions(data):
    # Accept a JSON array or dict with a key
    if isinstance(data, dict):
        # try common keys
        for k in ('questions','data','items'):
            if k in data and isinstance(data[k], list):
                data = data[k]
                break

    if not isinstance(data, list):
        raise ValueError('Parsed API response is not a list of questions')

    out = []
    for q in data:
        # expected fields
        question = q.get('question') if isinstance(q, dict) else None
        options = q.get('options') if isinstance(q, dict) else None
        correct = q.get('correct_answer') if isinstance(q, dict) else None
        explanation = q.get('explanation','') if isinstance(q, dict) else ''
        difficulty = q.get('difficulty','') if isinstance(q, dict) else ''
        # if options is list, convert
        if isinstance(options, list):
            opts = {chr(65+i): options[i] for i in range(min(4,len(options)))}
        elif isinstance(options, dict):
            opts = options
        else:
            opts = {}

        out.append({
            'question': question or str(q),
            'options': opts,
            'correct_answer': str(correct or '').strip(),
            'explanation': explanation,
            'difficulty': difficulty,
        })

    return out


def _dummy_quiz(text, num_questions=5):
    """Generate simple placeholder questions when API is unavailable.

    This helps run the Streamlit app for development without API keys or packages.
    """
    # Build questions by using the selected sentence as the factual correct option
    # and using other sentences from the text as plausible distractors. This keeps
    # options readable and tied to the source material.
    sentences = [s.strip() for s in text.split('.') if s.strip()]
    # If sentences are too short or too few, try splitting by newline too
    if len(sentences) < 4:
        more = [s.strip() for s in text.split('\n') if s.strip()]
        sentences = sentences + [m for m in more if m not in sentences]

    out = []
    import random
    for i in range(num_questions):
        if not sentences:
            # fallback minimal question
            q_text = 'Which of the following statements is true?'
            correct_text = 'Information unavailable in source.'
            distractor_texts = ['Not stated', 'Irrelevant', 'None of the above']
        else:
            idx = i % len(sentences)
            source_sent = sentences[idx].rstrip(' .')
            # Correct option: the source sentence phrased as a standalone statement
            correct_text = source_sent + '.'
            # Select up to 3 other sentences as distractors
            other_idxs = [j for j in range(len(sentences)) if j != idx]
            rand = random.Random(i)
            rand.shuffle(other_idxs)
            distractor_texts = []
            for j in other_idxs[:3]:
                d = sentences[j].rstrip(' .')
                # Make sure distractor is not identical
                if d and d != source_sent:
                    distractor_texts.append(d + '.')
            # If we don't have enough distinct distractors, create generic but plausible distractors
            while len(distractor_texts) < 3:
                distractor_texts.append('This is a related concept but not the main fact.')

            q_text = f"According to the source, which of the following is true about: {source_sent[:140]}?"

        options_values = [correct_text] + distractor_texts[:3]
        # shuffle deterministically for stability
        rand2 = random.Random(i)
        rand2.shuffle(options_values)

        opts_order = ['A', 'B', 'C', 'D']
        options_map = {opts_order[j]: options_values[j] for j in range(4)}
        # find correct letter
        correct_letter = next(k for k,v in options_map.items() if v == correct_text)

        out.append({
            'question': q_text,
            'options': options_map,
            'correct_answer': correct_letter,
            'explanation': f"Based on the source sentence: '{correct_text}'",
            'difficulty': ['Easy','Medium','Hard'][i % 3]
        })

    return out
