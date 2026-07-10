import re
from app.core.llm import llm


def extract_hcp_name(user_input):

    prompt = f"""
Extract only the doctor's name from this sentence.

Sentence:
{user_input}

Return ONLY the doctor's name.

Examples:
Input: Show Dr. Rajesh interactions
Output: Dr. Rajesh

Input: Find meetings with Dr. Mehta
Output: Dr. Mehta

Input: Display history of Dr. Anjali
Output: Dr. Anjali
"""

    response = llm.invoke(prompt)

    name = response.content.strip()

    name = re.sub(r"```", "", name)

    return name