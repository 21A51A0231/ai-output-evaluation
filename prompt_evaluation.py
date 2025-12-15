# Prompt-based AI response evaluation (simulation)

responses = [
    {
        "task": "summarization",
        "prompt": "Summarize the following text in 2 lines.",
        "ai_output": "This text explains how AI systems are evaluated using human feedback.",
        "quality": "Good"
    },
    {
        "task": "rewriting",
        "prompt": "Rewrite the sentence in simple English.",
        "ai_output": "AI helps people check data easily.",
        "quality": "Good"
    },
    {
        "task": "classification",
        "prompt": "Classify the text as Technical or Non-Technical.",
        "ai_output": "Technical",
        "quality": "Needs Review"
    }
]

print("AI Prompt Evaluation Results:\n")

for r in responses:
    print(f"Task            : {r['task']}")
    print(f"Prompt Used     : {r['prompt']}")
    print(f"AI Output       : {r['ai_output']}")
    print(f"Quality Review  : {r['quality']}")
    print("-" * 40)