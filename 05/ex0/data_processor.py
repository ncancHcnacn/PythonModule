from abc import ABC, abstractmethod
from typing import Any


class DataError(Exception):
    pass


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._index = 0
        self._buffer: list[str] = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if len(self._buffer) == 0:
            raise DataError("No data in buffer.")
        index = self._index
        element = self._buffer.pop(0)
        self._index += 1
        return (index, str(element))


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, int) or isinstance(data, float):
            return True
        if isinstance(data, list):
            for e in data:
                if isinstance(e, bool) or not isinstance(e, (int, float)):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise DataError("Improper numeric data")
        if not isinstance(data, list):
            self._buffer.append(str(data))
        else:
            for num in data:
                self._buffer.append(str(num))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            for e in data:
                if not isinstance(e, str):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise DataError("Improper text data")
        if not isinstance(data, list):
            self._buffer.append(data)
        else:
            for string in data:
                self._buffer.append(string)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            if "log_level" not in data or "log_message" not in data:
                return False
            for k, v in data.items():
                if not isinstance(k, str) or not isinstance(v, str):
                    return False
            return True
        if isinstance(data, list):
            for e in data:
                if not isinstance(e, dict):
                    return False
                if "log_level" not in e or "log_message" not in e:
                    return False
                for k, v in e.items():
                    if not isinstance(k, str) or not isinstance(v, str):
                        return False
            return True
        return False

    def ingest(self, data: dict | list[dict]) -> None:
        if not self.validate(data):
            raise DataError("Improper log data")
        if not isinstance(data, list):
            to_ingest = f"{data['log_level']}: {data['log_message']}"
            self._buffer.append(to_ingest)
        else:
            for e in data:
                to_ingest = f"{e['log_level']}: {e['log_message']}"
                self._buffer.append(to_ingest)


def main() -> None:
    num = NumericProcessor()
    wrong_num_data1 = "Hello"
    wrong_num_data2 = "foo"
    good_num_data = [1, 2, 3, 4, 5]

    txt = TextProcessor()
    good_txt_data = ["Hello", "Nexus", "World"]

    log = LogProcessor()
    wrong_log_data = "Hello"
    good_log_data = [{"log_level": "NOTICE",
                      "log_message": "Connection to server"},
                     {"log_level": "ERROR",
                      "log_message": "Unauthorized access!!"}]

    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    print(" Trying to validate input '42': ", end="")
    print(f"{num.validate(42)}")
    print(" Trying to validate input 'Hello': ", end="")
    print(f"{num.validate(wrong_num_data1)}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num.ingest(wrong_num_data2)
    except DataError as error:
        print(f" Got exception: {error}")
    print(f" Processing data: {good_num_data}")
    print(" Extracting 3 values...")
    num.ingest(good_num_data)
    for _ in range(0, 3, 1):
        duo = num.output()
        print(f" Numeric value {duo[0]}: {duo[1]}")

    print("\nTesting Text Processor...")
    print(" Trying to validate input '42': ", end="")
    print(f"{txt.validate(42)}")
    print(f" Processing data: {good_txt_data}")
    print(" Extracting 1 value...")
    txt.ingest(good_txt_data)
    duo = txt.output()
    print(f" Text value {duo[0]}: {duo[1]}")

    print("\nTesting Log Processor...")
    print(" Trying to validate input 'Hello': ", end="")
    print(f"{log.validate(wrong_log_data)}")
    print(f" Processing data: {good_log_data}")
    print(" Extracting 2 values...")
    log.ingest(good_log_data)
    for _ in range(0, 2, 1):
        duo = log.output()
        print(f" Log entry {duo[0]}: {duo[1]}")


if __name__ == "__main__":
    main()
