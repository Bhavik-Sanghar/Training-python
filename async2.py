import asyncio
import random
import time

async def prepare_food(order):
    delay = random.randint(1, 4)
    print(f"Preparing {order} ({delay}s)")
    await asyncio.sleep(delay)
    print(f"{order} is ready")
    return order


async def deliver_food(order):
    delay = random.randint(1, 3)
    print(f"Delivering {order} ({delay}s)")
    await asyncio.sleep(delay)
    print(f"{order} delivered")
    return order

orders = ["Pizza", "Burger", "Pasta", "Sandwich"]


async def main():
    prepare = []
    for order in orders:
        temp = asyncio.create_task(prepare_food(order))
        prepare.append(temp)
    
    res = await asyncio.gather(*prepare)
    print(res)

asyncio.run(main())