from simulator.threat_classifier import ThreatClassifier

classifier = ThreatClassifier()

scores = [0.93, 0.78, 0.61, 0.41]

for s in scores:
    print(s, "->", classifier.classify(s))