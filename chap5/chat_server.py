import asyncio
from chat_streams import split_lines, write


async def handle_connection(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    todo = set()

    def write_soon(msg: bytes) -> None:
        todo.add(asyncio.create_task(write(writer, msg)))

    addr = writer.get_extra_info('peername')
    write_soon(b"Welcome!  Please introduct yourself.\n")
    async for message in split_lines(reader):
        text = message.decode()
        print(f"Received {text!r} from {addr!r}")
        write_soon(message)
        if text == 'quit':
            break

    await asyncio.wait(todo)
    print("Closing the connection")
    writer.close()


async def main() -> None:
    server = await asyncio.start_server(handle_connection, host='127.0.0.1', port=8888)
    addr = server.sockets[0].getsockname() if server.sockets else "unknown"
    print(f"Serving on {addr}")
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
