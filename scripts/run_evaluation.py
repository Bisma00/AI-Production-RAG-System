from pprint import pprint

from app.evaluation.evaluator import RAGEvaluator


evaluator = RAGEvaluator()

report = evaluator.evaluate()

print("\nEVALUATION REPORT:\n")

pprint(report)