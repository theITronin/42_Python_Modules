from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._stored_data: list[str] = []
        self._rank = 0
        self._total_processed = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._stored_data:
            raise ValueError("No data available")
        result = (self._rank, self._stored_data.pop(0))
        self._rank += 1
        return result

    def get_total_processed(self) -> int:
        return self._total_processed

    def get_remaining_processed(self) -> int:
        return len(self._stored_data)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for i in data:
                if not isinstance(i, (int, float)):
                    return False
            return True
        elif isinstance(data, (int, float)):
            return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if self.validate(data):
            print(f" Processing data: {data}")
            if isinstance(data, list):
                for item in data:
                    self._stored_data.append(str(item))
                    self._total_processed += 1
            else:
                self._stored_data.append(str(data))
                self._total_processed += 1
        else:
            raise ValueError(" Improper numeric data")


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for i in data:
                if not isinstance(i, str):
                    return False
            return True
        elif isinstance(data, str):
            return True
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        if self.validate(data):
            print(f" Processing data: {data}")
            if isinstance(data, list):
                for item in data:
                    self._stored_data.append(item)
                    self._total_processed += 1
            else:
                self._stored_data.append(data)
                self._total_processed += 1
        else:
            raise ValueError(" Improper text data")


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for i in data:
                if not isinstance(i, dict):
                    return False
                for key, value in i.items():
                    if not isinstance(key, str):
                        return False
                    elif not isinstance(value, str):
                        return False
            return True
        if not isinstance(data, dict):
            return False
        for key, value in data.items():
            if not isinstance(key, str):
                return False
            elif not isinstance(value, str):
                return False
        return True

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if self.validate(data):
            print(f" Processing data: {data}")
            if isinstance(data, list):
                for item in data:
                    self._stored_data.append(
                        f"{item['log_level']}: {item['log_message']}")
                    self._total_processed += 1
            else:
                self._stored_data.append(
                    f"{data['log_level']}: {data['log_message']}")
                self._total_processed += 1
        else:
            raise ValueError(" Improper log data")


class DataStream:
    def __init__(self) -> None:
        self._procs: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._procs.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for data in stream:
            check_proc = False
            for proc in self._procs:
                if proc.validate(data):
                    proc.ingest(data)
                    check_proc = True
                    break
            if not check_proc:
                print(f"DataStream error - "
                      f"Can't process element in stream: {data}")

    def print_processors_stats(self) -> None:
        print("=== DataStream statistics ===")
        if not self._procs:
            print("No processor found, no data")
        else:
            for proc in self._procs:
                name = type(proc).__name__.replace("Processor", " Processor")
                total = proc.get_total_processed()
                remaining = proc.get_remaining_processed()
                print(f"{name}: total {total} items processed, "
                      f"remaining {remaining} on processor")


def main() -> None:
    print("=== Code Nexus - Data Stream ===")
    print("\nInitialize Data Stream...")
    datastream = DataStream()
    datastream.print_processors_stats()
    print("\nRegistering Numeric Processor")
    numeric = NumericProcessor()
    datastream.register_processor(numeric)
    batch = [
        'Hello world', [3.14, -1, 2.71],
        [{'log_level': 'WARNING',
          'log_message': 'Telnet access! Use ssh instead'},
         {'log_level': 'INFO', 'log_message': 'User wil isconnected'}],
        42, ['Hi', 'five']
        ]
    print(f"\nSend first batch of data on stream: {batch}")
    datastream.process_stream(batch)
    datastream.print_processors_stats()
    print("\nRegistering other data processors")
    text = TextProcessor()
    datastream.register_processor(text)
    log = LogProcessor()
    datastream.register_processor(log)
    print("Send the same batch again")
    datastream.process_stream(batch)
    datastream.print_processors_stats()
    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    for i in range(3):
        numeric.output()
    for i in range(2):
        text.output()
    log.output()
    datastream.print_processors_stats()


if __name__ == "__main__":
    main()
