"""
Cognitive Style Detection and Management Module

This module defines cognitive learning styles and provides functionality
to detect learner preferences through diagnostic questions or manual selection.
"""

# Define cognitive learning styles
COGNITIVE_STYLES = {
    "analytical": {
        "name": "Analytical/Logical",
        "description": "Prefers step-by-step reasoning, cause-effect relationships, and logical deduction",
        "keywords": ["why", "cause", "effect", "logic", "reason", "analyze", "deduce", "prove"],
        "icon": "🧠"
    },
    "verbal": {
        "name": "Verbal/Linguistic", 
        "description": "Learns best through words, definitions, and text-based comprehension",
        "keywords": ["define", "explain", "describe", "meaning", "terminology", "word", "phrase"],
        "icon": "📝"
    },
    "visual": {
        "name": "Visual/Spatial",
        "description": "Prefers spatial reasoning, patterns, and structured thinking about relationships",
        "keywords": ["structure", "pattern", "relationship", "organize", "arrange", "hierarchy", "connection", "flow"],
        "icon": "👁️"
    },
    "creative": {
        "name": "Intuitive/Creative",
        "description": "Enjoys scenario-based thinking, hypothetical situations, and open-ended problems",
        "keywords": ["imagine", "what if", "scenario", "create", "design", "hypothetical", "predict"],
        "icon": "💡"
    }
}

# Diagnostic questions to identify cognitive style
DIAGNOSTIC_QUIZ = [
    {
        "question": "When learning a new concept, you prefer to:",
        "options": {
            "A": "Break it down into logical steps and understand the reasoning",
            "B": "Read detailed explanations and definitions",
            "C": "Understand the structure and how components relate to each other",
            "D": "Explore creative applications and 'what-if' scenarios"
        },
        "style_map": {
            "A": "analytical",
            "B": "verbal",
            "C": "visual",
            "D": "creative"
        }
    },
    {
        "question": "When solving problems, you tend to:",
        "options": {
            "A": "Use systematic analysis and logical deduction",
            "B": "Rely on understanding terminology and definitions",
            "C": "Organize information by patterns and relationships",
            "D": "Think of innovative or unconventional approaches"
        },
        "style_map": {
            "A": "analytical",
            "B": "verbal",
            "C": "visual",
            "D": "creative"
        }
    },
    {
        "question": "In assessments, you perform best with questions that:",
        "options": {
            "A": "Test cause-and-effect reasoning and logic",
            "B": "Ask for definitions and explanations",
            "C": "Test understanding of structures and hierarchies",
            "D": "Present hypothetical scenarios to analyze"
        },
        "style_map": {
            "A": "analytical",
            "B": "verbal",
            "C": "visual",
            "D": "creative"
        }
    },
    {
        "question": "When studying, you find it most helpful to:",
        "options": {
            "A": "Work through logical proofs and derivations",
            "B": "Memorize key terms and their meanings",
            "C": "Organize concepts by their relationships and patterns",
            "D": "Imagine real-world applications and examples"
        },
        "style_map": {
            "A": "analytical",
            "B": "verbal",
            "C": "visual",
            "D": "creative"
        }
    }
]


def detect_cognitive_style(answers):
    """
    Detect cognitive style from diagnostic quiz answers.
    
    Args:
        answers: List of answer letters (e.g., ['A', 'B', 'C', 'D'])
    
    Returns:
        str: Detected cognitive style key
    """
    style_scores = {
        "analytical": 0,
        "verbal": 0,
        "visual": 0,
        "creative": 0
    }
    
    for i, answer in enumerate(answers):
        if i < len(DIAGNOSTIC_QUIZ):
            style = DIAGNOSTIC_QUIZ[i]["style_map"].get(answer.upper())
            if style:
                style_scores[style] += 1
    
    # Return style with highest score
    return max(style_scores, key=style_scores.get)


def get_style_info(style_key):
    """
    Get detailed information about a cognitive style.
    
    Args:
        style_key: Key of the cognitive style
    
    Returns:
        dict: Style information
    """
    return COGNITIVE_STYLES.get(style_key, COGNITIVE_STYLES["verbal"])


def get_style_prompt_instructions(style_key):
    """
    Generate prompt instructions for quiz generation based on cognitive style.
    
    Args:
        style_key: Key of the cognitive style
    
    Returns:
        str: Prompt instructions to append to quiz generation
    """
    instructions = {
        "analytical": """
COGNITIVE STYLE ADAPTATION - Analytical/Logical:
YOU MUST use these patterns in EVERY question for analytical learners:
- Start questions with: "Why...", "How...", "What causes...", "What is the reason..."
- Focus on cause-and-effect relationships and logical reasoning
- Test understanding of: mechanisms, processes, logical sequences, causal chains
- Use words: why, because, cause, effect, leads to, results in, therefore, logic, reason
- Ask about: reasoning steps, deduction, proof, analysis, systematic approaches

MANDATORY QUESTION FORMATS (use these):
✓ "Why does [X] cause [Y]?"
✓ "What is the logical reason for [X]?"
✓ "How does [X] lead to [Y]?"
✓ "What causes [X] to occur?"
✓ "Which factor is the primary reason for [X]?"

AVOID: Simple factual recall without reasoning ("What is X?")
""",
        "verbal": """
COGNITIVE STYLE ADAPTATION - Verbal/Linguistic:
YOU MUST use these patterns in EVERY question for verbal learners:
- Start questions with: "What does [term] mean?", "Define...", "Which term describes...", "What is meant by..."
- Focus on definitions, terminology, word meanings, and explanations
- Test understanding of: vocabulary, concepts, descriptions, terminology
- Use words: define, meaning, term, refers to, known as, called, describe, explain
- Ask about: definitions, word usage, terminology, conceptual explanations

MANDATORY QUESTION FORMATS (use these):
✓ "What does the term [X] mean?"
✓ "Define [X] in the context of..."
✓ "Which term best describes [X]?"
✓ "What is meant by [X]?"
✓ "The phrase '[X]' refers to..."

AVOID: Questions without clear terminology focus
""",
        "visual": """
COGNITIVE STYLE ADAPTATION - Visual/Spatial:
YOU MUST use these patterns in EVERY question for visual/spatial learners:
- Start questions with: "What is the structure of...", "How are [X] organized...", "What is the relationship between..."
- Focus on spatial relationships, hierarchies, patterns, and structural organization
- Test understanding of: structures, arrangements, hierarchies, patterns, connections, relationships
- Use words: structure, organized, arranged, hierarchy, pattern, relationship, connected, flow, sequence
- Ask about: organizational structures, component relationships, hierarchical arrangements

MANDATORY QUESTION FORMATS (use these):
✓ "What is the structure of [X]?"
✓ "How are [components] organized in [system]?"
✓ "What is the hierarchical relationship between [X] and [Y]?"
✓ "Which pattern best describes [X]?"
✓ "How are [X] and [Y] connected in the system?"

AVOID: Questions without structural or organizational focus
""",
        "creative": """
COGNITIVE STYLE ADAPTATION - Intuitive/Creative:
YOU MUST use these patterns in EVERY question for creative learners:
- Start questions with: "What would happen if...", "How could you apply...", "Imagine a scenario where...", "If [X] changed..."
- Focus on hypothetical scenarios, applications, predictions, and creative thinking
- Test understanding of: applications, predictions, scenarios, innovative uses, real-world examples
- Use words: if, would, could, imagine, scenario, apply, example, predict, suppose, what if
- Ask about: hypothetical situations, practical applications, predictions, innovative solutions

MANDATORY QUESTION FORMATS (use these):
✓ "What would happen if [X] were changed?"
✓ "How could [concept] be applied to [scenario]?"
✓ "If [condition], what would be the result?"
✓ "Imagine a scenario where [X]—what would occur?"
✓ "Which example best demonstrates [concept] in practice?"

AVOID: Questions without hypothetical or application-based framing
"""
    }
    
    return instructions.get(style_key, instructions["verbal"])


def calculate_cognitive_alignment(question_text, style_key):
    """
    Calculate how well a question aligns with a cognitive style.
    
    Args:
        question_text: The question text to analyze
        style_key: The target cognitive style
    
    Returns:
        float: Alignment score between 0.0 and 1.0
    """
    style_info = COGNITIVE_STYLES.get(style_key)
    if not style_info:
        return 0.5
    
    keywords = style_info["keywords"]
    question_lower = question_text.lower()
    
    # Count keyword matches with partial matching
    matches = 0
    for keyword in keywords:
        if keyword in question_lower:
            matches += 1
    
    # Base score from keyword matches
    if len(keywords) == 0:
        base_score = 0.5
    else:
        # More generous scoring: any match gives significant credit
        base_score = min((matches / len(keywords)) * 3.0, 1.0)
    
    # Additional heuristics for each style
    bonus = 0.0
    
    if style_key == "analytical":
        # Look for reasoning patterns
        analytical_patterns = ["why", "how", "because", "therefore", "result", "leads to", "causes", "effect"]
        pattern_matches = sum(1 for p in analytical_patterns if p in question_lower)
        bonus = min(pattern_matches * 0.15, 0.3)
    
    elif style_key == "verbal":
        # Look for definition/explanation patterns
        verbal_patterns = ["define", "meaning", "term", "refers to", "known as", "called", "describe"]
        pattern_matches = sum(1 for p in verbal_patterns if p in question_lower)
        bonus = min(pattern_matches * 0.15, 0.3)
    
    elif style_key == "visual":
        # Look for structural/organizational patterns
        visual_patterns = ["structure", "organized", "arranged", "hierarchy", "relationship", "connected", "pattern"]
        pattern_matches = sum(1 for p in visual_patterns if p in question_lower)
        bonus = min(pattern_matches * 0.15, 0.3)
    
    elif style_key == "creative":
        # Look for creative/hypothetical patterns
        creative_patterns = ["if", "would", "could", "imagine", "suppose", "scenario", "example", "apply"]
        pattern_matches = sum(1 for p in creative_patterns if p in question_lower)
        bonus = min(pattern_matches * 0.15, 0.3)
    
    # Combine base score and bonus, ensure minimum reasonable score
    final_score = min(base_score + bonus, 1.0)
    
    # If question is substantive (>10 words), give benefit of doubt with minimum score
    word_count = len(question_lower.split())
    if word_count > 10 and final_score < 0.4:
        final_score = max(final_score, 0.4)
    
    return final_score
