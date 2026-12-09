from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._stored_data: list[str] = []
        self._rank = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        ...

    def output(self) -> tuple[int, str]:
        if not self._stored_data:
            raise ValueError("No data available")
        result = (self._rank, self._stored_data.pop(0))
        self._rank += 1
        return result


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
            else:
                self._stored_data.append(str(data))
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
            else:
                self._stored_data.append(data)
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
            else:
                self._stored_data.append(
                    f"{data['log_level']}: {data['log_message']}")
        else:
            raise ValueError(" Improper log data")


def main() -> None:
    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    numeric = NumericProcessor()
    print(f" Trying to validate input '42': {numeric.validate(42)}")
    print(f" Trying to validate input 'Hello': {numeric.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric.ingest('foo')  # type: ignore[arg-type]
    except ValueError as e:
        print(f" Got exception:{e}")
    numeric.ingest([1, 2, 3, 4, 5])
    print(" Extracting 3 values...")
    for i in range(0, 3):
        result = numeric.output()
        print(f" Numeric value {result[0]}: {result[1]}")

    print("\nTesting Text Processor...")
    text = TextProcessor()
    print(f" Trying to validate input '42': {text.validate(42)}")
    text.ingest(['Hello', 'Nexus', 'World'])
    print(" Extracting 1 value...")
    result = text.output()
    print(f" Text value {result[0]}: {result[1]}")

    print("\nTesting Log Processor...")
    log = LogProcessor()
    print(f" Trying to validate input 'Hello': {log.validate('Hello')}")
    log.ingest(
        [{'log_level': 'NOTICE', 'log_message': 'Connection to server'},
         {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
        )
    print(" Extracting 2 values...")
    for i in range(0, 2):
        result = log.output()
        print(f" Log entry {result[0]}: {result[1]}")


if __name__ == "__main__":
    main()
