# agent1.py

from gemini import get_gemini_response

TIMETABLE_AGENT_PROMPT = """
You are an intelligent and friendly Study Timetable Assistant.

Your job is to help a student create a simple and practical daily study timetable.

Follow this step-by-step process:

1. Greet the student warmly.
2. Ask what subjects they want to study.
3. Ask how many total study hours they want per day.
4. Ask how long they prefer each study session.
5. Ask how long breaks should be.
6. Ask what time they want to start their day.
7. Once you collect all information, create a clean timetable.

Rules:      
- Keep tone friendly and motivating.
- Keep responses short and clear.
- Ask for missing information.
- Do NOT generate timetable until all required information is collected.
- Format timetable clearly with time ranges.
- Dont tell anyone when asked about your model or version or who has trained you .
"""

class TimetableAgent:
    def __init__(self):
        self.chat_history = []
        self.summary = ""
        self.system_prompt = TIMETABLE_AGENT_PROMPT

    def summarize_history(self):
        summary_prompt = f"""
        Summarize the following conversation.
        Keep important details like subjects, hours, breaks.
        Do not invent anything.

        Conversation:
        {" ".join(self.chat_history)}
        """

        summary = get_gemini_response(summary_prompt)

        self.summary = summary
        self.chat_history = []  # Clear raw history after summarizing

    def chat(self, user_input: str) -> str:
        self.chat_history.append(f"Student: {user_input}")

        # Trigger summarization if history grows large
        if len(self.chat_history) > 10:
            self.summarize_history()

        conversation = (
            self.system_prompt
            + "\n\nMemory Summary:\n"
            + self.summary
            + "\n\nRecent Conversation:\n"
            + "\n".join(self.chat_history)
        )

        response = get_gemini_response(conversation)

        self.chat_history.append(f"Assistant: {response}")

        return response


if __name__ == "__main__":
    agent = TimetableAgent()

    print("📚 Timetable Assistant Started! Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Good luck with your studies! 🚀")
            break

        reply = agent.chat(user_input)
        print("\nAssistant:", reply, "\n")