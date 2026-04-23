CLASSIFY_PROMPT = """
Classify the support ticket.

Subject: {subject}
Body: {body}

Return JSON:
department (Billing / Technical / Account / Other)
urgency (Critical / High / Normal / Low)
"""

SUMMARY_PROMPT = """
Analyze the support ticket.

Subject: {subject}
Body: {body}

Return JSON:
issue_summary
root_cause
suggested_action
sentiment (Angry / Neutral / Satisfied)
"""

REPLY_PROMPT = """
Write a professional support reply.

Subject: {subject}
Body: {body}

The issue is critical. Be polite and helpful.
"""