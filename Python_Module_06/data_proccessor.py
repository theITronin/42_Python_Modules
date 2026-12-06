from typing import Any
from abc import ABC, abstractmethod

class DataProcessor(ABC):
    def __init__(self) -> None:
        self.stored_data = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass
    
    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass
    
    def output(self) -> tuple[int, str]:
        print(self.stored_data.pop(0))
        
            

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
            self.stored_data.append(data)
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
            self.stored_data.append(data)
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
            self.stored_data.append(data)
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
        numeric.ingest('foo')
    except ValueError as e:
        print(f" Got exception:{e}")
    numeric.ingest([1, 2, 3, 4, 5])
    print(" Extracting 3 values...")
    for i in range(0, 3):
        print(f" Numeric value {i}: {numeric.output()}")

if __name__ == "__main__":
    main()
    
# El numeric no funciona bien, tengo que guardar los valores como un string.
