import asyncio
from spade.agent import Agent
from spade.behaviour import OneShotBehaviour

class HelloBehaviour(OneShotBehaviour):
    async def run(self):
        print("Hello World! I am Eugene's SPADE agent.")
        await self.agent.stop()

class DummyAgent(Agent):
    async def setup(self):
        print("Agent starting...")
        self.add_behaviour(HelloBehaviour())

async def main():
    agent = DummyAgent("ebaidoo049@xmpp.jp", "123456789")
    

    await agent.start()
    print("Agent is now running.")

    
    while agent.is_alive():
        try:
            await asyncio.sleep(1)
        except KeyboardInterrupt:
            await agent.stop()
            break
    print("Agent stopped.")

if __name__ == "__main__":
    asyncio.run(main())