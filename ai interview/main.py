import asyncio
from AI_interview import team_Config, interview

async def main():
    job = input("Enter the job position: ")
    team = await team_Config(job)
    print(f"\n--- Starting {job} Interview ---\n")
    await interview(team)

if __name__ == "__main__":
    asyncio.run(main())