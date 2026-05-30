import json
import time

from app.generation.rag_pipeline import RAGPipeline


class RAGEvaluator:

    def __init__(self):

        self.pipeline = RAGPipeline()

    def load_questions(
        self,
        path="benchmark/questions.json"
    ):

        with open(path, "r") as file:

            return json.load(file)

    def evaluate(self):

        questions = self.load_questions()

        results = []

        total_latency = 0

        successful = 0

        for item in questions:

            question = item["question"]

            expected = item["expected_answer"]

            start_time = time.time()

            result = self.pipeline.run(question)

            latency = time.time() - start_time

            answer = result["answer"]

            grounded = expected.lower() in answer.lower()

            if grounded:
                successful += 1

            total_latency += latency

            results.append({

                "question": question,

                "expected": expected,

                "answer": answer,

                "grounded": grounded,

                "latency": round(latency, 2),

                "model": result["model"]
            })

        accuracy = successful / len(questions)

        avg_latency = total_latency / len(questions)

        return {

            "accuracy": round(accuracy, 2),

            "average_latency": round(avg_latency, 2),

            "results": results
        }