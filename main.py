from playwright.sync_api import sync_playwright
from browser_use import Agent, Browser, ChatBrowserUse, ChatOpenAI
import asyncio
import os
PATH_FOR_CHROME='C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
PATH_FOR_BRAVE='C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe'
USER_FOR_BRAVE = 'C:\\Users\\lacap\\AppData\\Local\\BraveSoftware\\Brave-Browser\\User Data'

async def run_browser():
        browser = Browser(
            headless=False,
            executable_path=PATH_FOR_BRAVE,
            user_data_dir=USER_FOR_BRAVE,
            profile_directory='Default'
        )

        agent = Agent(
            task=
            """
            You will act as a QA tester. Here are your tasks:
            1. Open https://docs.google.com/spreadsheets/d/1ohkp8jL8Jc8Mn5PB_2lKr9Lj3eI--UuDG_lQB9mWtUg/edit?gid=1393571951#gid=1393571951 this is a Google Sheet.
            2. You will see two columns of which contains a row of metadata: Actual Metadata (B Column), whcih came from the AI itself, and Expected Metadata (C Column), which is the test criteria. Your task is to cross-check the values. Use Window Keyboard shortcut keys to find the columns and cells (for example, CRTL + f)
            3. There's a column called QA notes (D Column). I need you to specify what are values that are present in both metadatas and which are missing and put it in a cell below the column.
            4. You will write in cell D2 about your analysis. You don't need to be explanatory. It needs to be concise but insightful. You simply need to click on the cell and write on it. No to do it through Javascript as we are dealing with Google Sheets.
            """,
            llm=ChatOpenAI(model="gpt-5-mini"),
            browser=browser,
        )
        res = await agent.run()
        print(f'Task Completed: {res}')
if __name__ == "__main__":
    asyncio.run(run_browser())
