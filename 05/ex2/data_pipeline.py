from abc import ABC, abstractmethod
from typing import Any, Protocol


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSVExport:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(v for _, v in data))


class JSONExport:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        output = ""
        for index, content in data:
            output += f'"item_{index}": "{content}", '
        output = output.removesuffix(", ")
        print("{" + output + "}")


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        if len(self._proc) == 0:
            print("No processor found, no data to output")
            return None
        for proc in self._proc:
            data = []
            for _ in range(0, nb, 1):
                try:
                    data.append(proc.output())
                except DataError:
                    break
            plugin.process_output(data)


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===\n")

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
    data2: list[Any] = [
        21,
        ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
        [
            {
                'log_level': 'ERROR',
                'log_message': '500 server crash',
            },
            {
                'log_level': 'NOTICE',
                'log_message': 'Certificate expires in 10 days',
            },
        ],
        [32, 42, 64, 84, 128, 168],
        'World hello',
    ]
    print("Initialize Data Stream...\n")
    ds.print_processors_stats()
    print("\nRegistering Processors\n")
    ds.register_processor(num_pro)
    ds.register_processor(txt_pro)
    ds.register_processor(log_pro)
    print(f"Send first batch of data on stream: {data}\n")
    ds.process_stream(data)
    ds.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    ds.output_pipeline(3, CSVExport())

    print("")
    ds.print_processors_stats()

    print(f"\nSend another batch of data: {data2}")
    ds.process_stream(data2)

    print("")
    ds.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    ds.output_pipeline(5, JSONExport())

    print("")
    ds.print_processors_stats()


if __name__ == "__main__":
    main()
