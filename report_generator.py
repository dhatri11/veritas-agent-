from llm_utils import call_llm

def generate_competition_report(content, analysis_type="text"):
    prompt = f"""
    You are an AI agent. Analyze the following {analysis_type} content and generate a clear, simple report:

    Content: {content}

    Requirements:
    - Keep it simple
    - Explain what it means
    - Indicate if it's suspicious, harmful, fake, or normal
    - Add small recommendations
    """
    return call_llm(prompt)
