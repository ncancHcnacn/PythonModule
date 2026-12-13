from abc import ABC, abstractmethod
from typing import Any


class DataError(Exception):
    pass


class DataStreamError(Exception):
    pass


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._index = 0
        self._buffer: list[str] = []
        self._counter = 0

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
            raise DataError("Invalid numeric data")
        if not isinstance(data, list):
            self._counter += 1
            self._buffer.append(str(data))
        else:
            for num in data:
                self._counter += 1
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
            raise DataError("Invalid text data")
        if not isinstance(data, list):
            self._counter += 1
            self._buffer.append(data)
        else:
            for string in data:
                self._counter += 1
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
            raise DataError("Invalid log data")
        if not isinstance(data, list):
            self._counter += 1
            to_ingest = f"{data['log_level']}: {data['log_message']}"
            self._buffer.append(to_ingest)
        else:
            for e in data:
                self._counter += 1
                to_ingest = f"{e['log_level']}: {e['log_message']}"
                self._buffer.append(to_ingest)


class DataStream():
    def __init__(self) -> None:
        self._proc: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        if not isinstance(proc, DataProcessor):
            raise DataStreamError("")
        else:
            self._proc.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        if len(self._proc) == 0:
            raise DataStreamError("")
        for element in stream:
            try:
                for proc in self._proc:
                    if proc.validate(element):
                        proc.ingest(element)
                        break
                else:
                    raise DataStreamError(f": {element}")
            except DataStreamError as e:
                print(f"DataStream error - Can't process element in stream{e}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if len(self._proc) == 0:
            print("No processor found, no data")
            return None
        for proc in self._proc:
            if isinstance(proc, NumericProcessor):
                print(f"Numeric Processor: total {proc._counter} "
                      "items processed, remaining "
                      f"{len(proc._buffer)} on processor")
            if isinstance(proc, TextProcessor):
                print(f"Text Processor: total {proc._counter} "
                      "items processed, remaining "
                      f"{len(proc._buffer)} on processor")
            if isinstance(proc, LogProcessor):
                print(f"Log Processor: total {proc._counter} "
                      "items processed, remaining "
                      f"{len(proc._buffer)} on processor")


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")

    ds = DataStream()

    num_pro = NumericProcessor()
    txt_pro = TextProcessor()
    log_pro = LogProcessor()

    data: list[Any] = [
        'Hello world',
        [3.14, -1, 2.71],
        [
            {
                'log_level': 'WARNING',
                'log_message': 'Telnet access! Use ssh instead',
            },
            {
                'log_level': 'INFO',
                'log_message': 'User wil is connected',
            },
        ],
        42,
        ['Hi', 'five'],
    ]

    print("Initialize Data Stream...")
    ds.print_processors_stats()

    print("\nRegistering Numeric Processor\n")
    ds.register_processor(num_pro)

    print(f"Send first batch of data on stream: {data}")
    ds.process_stream(data)
    ds.print_processors_stats()

    print("\nRegistering other data processors")
    ds.register_processor(txt_pro)
    ds.register_processor(log_pro)

    print("Send the same batch again")
    ds.process_stream(data)
    ds.print_processors_stats()

    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    num_pro.output()
    num_pro.output()
    num_pro.output()
    txt_pro.output()
    txt_pro.output()
    log_pro.output()
    ds.print_processors_stats()


if __name__ == "__main__":
    main()
