import csv
import os


class MetricsLogger:

    def __init__(self):

        self.file_path = "reports/metrics.csv"

    def log(self, query, model, latency):

        file_exists = os.path.exists(self.file_path)

        with open(
            self.file_path,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(
                    ["query", "model", "latency"]
                )

            writer.writerow(
                [query, model, latency]
            )