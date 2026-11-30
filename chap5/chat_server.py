from typing import *

import asyncio
from chat_streams import split_lines, write


users: Dict[str, Callable[[bytes], None]] = {}


async def handle_connection(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    todo = set()

    def write_soon(msg: bytes) -> None:
        todo.add(asyncio.create_task(write(writer, msg)))

    write_soon(b"Welcome!  Please introduce yourself.\n")
    addr = writer.get_extra_info('peername')
    my_nick = ""
    async for message in split_lines(reader):
        text = message.decode()
        print(f"Received {text!r} from {addr!r}")
        if text == 'quit':
            write_soon(message)
            break
        if text.startswith("I'm "):
            command, my_nick = text.split(" ", 1)
            users[my_nick] = write_soon
        elif text.startswith("@"):
            if not my_nick:
                write_soon(b"Please introduce yourself.")
                continue
            at_nick, user_message = text.split(" ", 1)
            nick = at_nick[1:]
            if nick not in users:
                write_soon(b"Unknown user: " + nick.encode())
                continue
            user_message = f"<{my_nick}> {user_message}"
            users[nick](user_message.encode())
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
