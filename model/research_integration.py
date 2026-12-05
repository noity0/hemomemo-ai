"""
Research Integration Module
Improves how online research results are combined with stored knowledge
"""

import re
from typing import List, Tuple, Optional

def _integrate_research_with_memory(prompt: str, research_result: str, notes: List[str], top_score: float) -> str:
    """
    Properly integrate research results with stored knowledge based on relevance
    
    Args:
        prompt: Original user prompt
        research_result: Information fetched from online research
        notes: Relevant notes from memory
        top_score: Relevance score of the best matching note
        
    Returns:
        Integrated response combining research and memory
    """
    if not notes:
        return research_result
    
    # Extract key topics from the prompt
    prompt_topics = set(re.findall(r"[a-z]{2,}", prompt.lower()))
    
    # Extract key topics from research result
    research_topics = set(re.findall(r"[a-z]{2,}", research_result.lower()))
    
    # Find the most relevant note based on topic overlap
    best_note = None
    best_overlap = 0
    
    for note in notes[:3]:  # Only consider top 3 notes
        note_topics = set(re.findall(r"[a-z]{2,}", note.lower()))
        overlap = len(prompt_topics & note_topics)
        
        if overlap > best_overlap:
            best_overlap = overlap
            best_note = note
    
    if best_note and best_overlap >= 2:  # At least 2 overlapping topics
        # Create a structured response that integrates both sources
        integrated = f"{research_result}"
        
        # Add relevant memory information as a separate section
        if best_overlap >= 3:  # Strong overlap
            integrated += f"\n\nRelated information from my knowledge:\n{best_note}"
        else:  # Moderate overlap
            integrated += f"\n\nAdditional context from my knowledge:\n{best_note}"
            
        return integrated
    
    # If no strong overlap, still provide the research result but acknowledge the memory
    return f"{research_result}\n\nI've also checked my knowledge base for related information, but this research result appears to be most directly relevant to your question."

def _improve_research_relevance(prompt: str, research_result: str) -> str:
    """
    Improve the relevance of research results by focusing on the prompt's intent
    
    Args:
        prompt: Original user prompt
        research_result: Raw research result
        
    Returns:
        More focused research result
    """
    # Extract key entities/concepts from the prompt
    prompt_words = re.findall(r"\b\w+\b", prompt.lower())
    
    # Look for question words and extract the core question
    question_words = ["what", "how", "why", "when", "where", "who", "which"]
    question_parts = []
    
    words = prompt.lower().split()
    for i, word in enumerate(words):
        if word in question_words:
            # Take the question word and the next few words
            question_parts = words[max(0, i-1):i+5]
            break
    
    if not question_parts:
        question_parts = words[:5]
    
    core_question = " ".join(question_parts)
    
    # Try to find the most relevant section in the research result
    result_sentences = re.split(r'[.!?]', research_result)
    best_sentence = None
    best_score = 0
    
    for sentence in result_sentences:
        if len(sentence.strip()) < 10:
            continue
            
        sentence_words = set(re.findall(r"\b\w+\b", sentence.lower()))
        prompt_words_set = set(prompt_words)
        
        # Score based on word overlap
        overlap = len(prompt_words_set & sentence_words)
        score = overlap / len(prompt_words_set) if prompt_words_set else 0
        
        if score > best_score:
            best_score = score
            best_sentence = sentence.strip()
    
    # If we found a highly relevant section, focus on it
    if best_sentence and best_score >= 0.3:
        # Add context from the research result
        context = research_result.replace(best_sentence, "").strip()
        if context:
            return f"{best_sentence}\n\nContext: {context}"
        return best_sentence
    
    # Otherwise, return the original research result
    return research_result

def _enhance_research_response(prompt: str, research_result: str, notes: List[str], top_score: float) -> str:
    """
    Enhanced research response generation with proper integration
    
    Args:
        prompt: Original user prompt
        research_result: Raw research result
        notes: Relevant notes from memory
        top_score: Relevance score of the best matching note
        
    Returns:
        Enhanced research response
    """
    # First, improve the relevance of the research result
    focused_research = _improve_research_relevance(prompt, research_result)
    
    # Then integrate with memory
    integrated = _integrate_research_with_memory(prompt, focused_research, notes, top_score)
    
    return integrated