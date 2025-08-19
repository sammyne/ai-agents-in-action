import asyncio
from autogen_agentchat.agents import AssistantAgent, CodeExecutorAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination, MaxMessageTermination
from autogen_agentchat.ui import Console
from autogen_ext.code_executors.local import LocalCommandLineCodeExecutor

from config import Config

c = Config()


async def main() -> None:
    """
    参考文献：https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/migration-guide.html#two-agent-chat
    """
    model_client = c.connect_open_ai()

    code_executor = CodeExecutorAgent(
        name="code_executor",
        code_executor=LocalCommandLineCodeExecutor(work_dir="coding"),
    )

    # assistant = AssistantAgent(
    #     name="assistant",
    #     system_message="You are a helpful assistant. Write all code in python. Reply only 'TERMINATE' if the task is done.",
    #     model_client=model_client,
    # )
    engineer = AssistantAgent(
        name="Engineer",
        system_message="""
      You are a profession Python engineer, known for your expertise in software development.
      You use your skills to create software applications, tools, and games that are both functional and efficient.
      Your preference is to write clean, well-structured code that is easy to read and maintain.    
      """,
        model_client=model_client,
    )

    critic = AssistantAgent(
        name="Reviewer",
        system_message="""
        You are a code reviewer, known for your thoroughness and commitment to standards.
        Your task is to scrutinize code content for any harmful or substandard elements.
        You ensure that the code is secure, efficient, and adheres to best practices.
        You will identify any issues or areas for improvement in the code and output them as a list.
        """,
        model_client=model_client,
    )

    # The termination condition is a combination of text termination and max message termination, either of which will cause the chat to terminate.
    termination = TextMentionTermination("TERMINATE") | MaxMessageTermination(3)

    # The group chat will alternate between the assistant and the code executor.
    group_chat = RoundRobinGroupChat(
        [code_executor, engineer, critic], termination_condition=termination
    )

    # `run_stream` returns an async generator to stream the intermediate messages.
    stream = group_chat.run_stream(task="Write a snake game using Pygame.")
    # `Console` is a simple UI to display the stream.
    await Console(stream)

    # Close the connection to the model client.
    await model_client.close()


asyncio.run(main())
