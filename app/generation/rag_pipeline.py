from app.evaluation.metrics_logger import MetricsLogger
from app.retrieval.query_processor import QueryProcessor

from app.retrieval.hybrid_retriever import HybridRetriever

from app.reranking.cross_encoder_reranker import CrossEncoderReranker

from app.generation.prompt_builder import PromptBuilder

from app.generation.llm_client import LLMClient

from app.utils.logger import logger
from app.guardrails.input_guardrails import InputGuardrails

from app.guardrails.output_guardrails import OutputGuardrails
from app.utils.latency import LatencyTracker


class RAGPipeline:

    def __init__(self):

        self.query_processor = QueryProcessor()

        self.retriever = HybridRetriever()

        self.reranker = CrossEncoderReranker()

        self.prompt_builder = PromptBuilder()

        self.llm_client = LLMClient()

        self.input_guardrails = InputGuardrails()

        self.output_guardrails = OutputGuardrails()
        self.metrics_logger = MetricsLogger()

    def run(self, query):

        tracker = LatencyTracker()

        tracker.start()

        validation = self.input_guardrails.validate_query(query)

        if not validation["allowed"]:

            return {

                "query": query,

                "answer": "Query blocked by security guardrails.",

                "model": None,

                "sources": [],

                "latency": 0
            }

        processed_queries = self.query_processor.process_query(query)

        retrieved_docs = []

        for q in processed_queries:

            results = self.retriever.retrieve(q)

            retrieved_docs.extend(results)

        unique_docs = []

        seen = set()

        for doc in retrieved_docs:

            key = doc["content"]

            if key not in seen:

                seen.add(key)

                unique_docs.append(doc)

        reranked_docs = self.reranker.rerank(

            query,

            [
                doc["content"]
                for doc in unique_docs
            ]
        )

        final_docs = []

        for content in reranked_docs:

            for doc in unique_docs:

                if doc["content"] == content:

                    final_docs.append(doc)

        prompt = self.prompt_builder.build_prompt(

            query,

            final_docs
        )

        response = self.llm_client.generate(
            prompt
        )
        output_validation = self.output_guardrails.validate_response(

            response["answer"],

            final_docs
        )

        if not output_validation["valid"]:

            response["answer"] = (
                "Generated response failed grounding validation."
            )

        latency = tracker.stop()

        logger.info(
            f"RAG pipeline completed in {latency} seconds"
        )
        self.metrics_logger.log(
            query=query,
            model=response["model"],
            latency=latency
)

        return {

            "query": query,

            "answer": response["answer"],

            "model": response["model"],

            "sources": final_docs,

            "latency": latency
        }