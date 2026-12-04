from asyncio import Future

future = Future()
print(f"done? {future.done()}")
future.set_result(42)
print(f"done? {future.done()}")
print(f"{future.result()=}")
