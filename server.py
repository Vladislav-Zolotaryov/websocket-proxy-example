import asyncio
import websockets

async def handler(websocket):
    ip = websocket.remote_address[0]
    port = websocket.remote_address[1]
    print(f"[+] Client connected: {ip}:{port}")
    for key, value in websocket.request.headers.items():
        print(f"    {key}: {value}")

    try:
        async for message in websocket:
            print(f"[{ip}] Received: {message}")
            await websocket.send(message)
    except websockets.ConnectionClosed:
        pass
    finally:
        print(f"[-] Client disconnected: {ip}:{port}")

async def main():
    host = "0.0.0.0"
    port = 8765
    print(f"WebSocket echo server listening on ws://{host}:{port}")
    async with websockets.serve(handler, host, port):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())
