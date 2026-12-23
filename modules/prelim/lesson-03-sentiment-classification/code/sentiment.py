import math

# Simple Naive Bayes Logic
# Data: [Word, ProbabilityInPositive, ProbabilityInNegative]
vocab = {
    "amazing": [0.8, 0.1],
    "bad": [0.1, 0.7],
    "the": [0.5, 0.5]
}

sentence = "the amazing amazing amazing"
words = sentence.split()

# Initial prior probabilities
log_prob_pos = math.log(0.5)
log_prob_neg = math.log(0.5)

for word in words:
    if word in vocab:
        log_prob_pos += math.log(vocab[word][0])
        log_prob_neg += math.log(vocab[word][1])

print(f"Log Prob Positive: {log_prob_pos}")
print(f"Log Prob Negative: {log_prob_neg}")

if log_prob_pos > log_prob_neg:
    print("Prediction: POSITIVE")
else:
    print("Prediction: NEGATIVE")
