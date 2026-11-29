# utils/bloom.py

"""
Bloom Taxonomy Classifier (Dictionary-based)
--------------------------------------------
Instead of ML + W2V, we classify based on richer Bloom-level
keyword sets.

Order of matching from highest to lowest category.
If multiple match → highest Bloom category applies.
"""

keywords = {
    "create": [
        "design","build","develop","compose","formulate","propose","construct",
        "create","devise","assemble","generate","plan","produce","write",
        "invent","suggest","imagine","originate","prepare"
    ],
    "evaluate": [
        "evaluate","judge","assess","justify","recommend","argue","defend",
        "choose","critique","critically","verify","support","decide","prove",
        "select","rank","rate","prioritize","validate","conclude"
    ],
    "analyze": [
        "analyze","examine","differentiate","compare","contrast","classify",
        "investigate","breakdown","categorize","sort","organize","attribute",
        "distinguish","infer","deduce","outline","relate","structure","survey"
    ],
    "apply": [
        "apply","use","demonstrate","show","calculate","solve","perform",
        "implement","illustrate","practice","operate","model","choose","execute",
        "experiment","interpret","predict"
    ],
    "understand": [
        "explain","summarize","describe","discuss","review","identify","translate",
        "paraphrase","report","recognize","give example","outline","clarify"
    ],
    "remember": [
        "define","list","name","state","recall","label","write","what is",
        "mention","match","memorize","outline","select","who","when","where"
    ]
}


def bloom_level(text: str) -> str:
    """
    Match based on keyword dictionary.
    Priority: highest Bloom category first
    """
    t = text.lower()

    # check in order → highest level first
    order = ["create", "evaluate", "analyze", "apply", "understand", "remember"]

    for level in order:
        for kw in keywords[level]:
            if kw in t:
                return level.capitalize()

    # Default
    return "Understand"


if __name__ == "__main__":
    tests = [
        "Design a neural network to classify images",
        "Compare CNN and RNN architectures",
        "How to apply gradient descent",
        "Explain random forests",
        "List the properties of acid",
    ]
    for q in tests:
        print(q, "=>", bloom_level(q))
