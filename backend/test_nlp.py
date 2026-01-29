from agents.nlp_agent import nlp_agent

queries = [
    "Will it rain tomorrow in Mumbai?",
    "What is the price of wheat today?",
    "My tomato leaves have brown spots",
    "How can I improve crop yield?"
]

for q in queries:
    print(q)
    print(nlp_agent(q))
    print("-" * 40)
