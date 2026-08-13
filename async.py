import asyncio 
import time

async def my_counter(stop):
    for i in range(1,stop+1):
        print(i)
        await asyncio.sleep(1)
    print("Done")


async def task1():
    print("Task 1-1")
    await asyncio.sleep(1)
    print("Task 1-2")
    await asyncio.sleep(1)
    print("Task 1-Done")
    
async def task2():
    print("Task 2-1")
    await asyncio.sleep(1)
    print("Task 2-2")
    await asyncio.sleep(1)
    print("Task 2-Done")
    
async def main():
    task_1 = asyncio.create_task(task1())
    task_2 = asyncio.create_task(task2())
    
    await task_1
    await task_2    

async def get_user():
    print("Getting user...")
    await asyncio.sleep(2)
    print("Got user")
    return "John"


async def get_posts():
    print("Getting posts...")
    await asyncio.sleep(3)
    print("Got posts")
    return ["post1", "post2"]


async def get_notifications():
    print("Getting notifications...")
    await asyncio.sleep(1)
    print("Got notifications")
    return 5

async def api_calls():
    start = time.time()
    await asyncio.gather(
        get_user(),
        get_posts(),
        get_notifications()
    )
    print("Time took : " , time.time() - start)

if __name__ == '__main__':
    # asyncio.run(my_counter(10))
    # asyncio.run(main())
    asyncio.run(api_calls())