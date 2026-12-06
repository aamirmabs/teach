
from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

line_1 = "The weather is just freezing."
line_2 = "It's so bright and sunny today."

l1_result = classifier(line_1)
l2_result = classifier(line_2)

print(l1_result)
print(l2_result)


