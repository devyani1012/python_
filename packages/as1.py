import asyncio

async def check_balance():
    print("Checking account balance...")
    await asyncio.sleep(2)
    print("Balance checked successfully")


async def transaction_report():
    print("Generating transaction report...")
    await asyncio.sleep(1)
    print("Report generated successfully")


async def main():
    await asyncio.gather(
        check_balance(),
        transaction_report()
    )


asyncio.run(main())