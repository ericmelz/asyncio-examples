from typing import Iterator


class Reader:
    def readline(self) -> bytes:
        ...

    def __iter__(self) -> Iterator[bytes]:
        return self
    
    def __next__(self) -> bytes:
        val = self.readline()
        if val == b'':
            raise StopIteration
        return val

