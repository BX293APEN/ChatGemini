from ChatGemini import ChatGemini

if __name__ == "__main__":
    with ChatGemini(
        model="gemini-3.5-flash-lite",
        option_gemini={"thinking_level": "medium"},
    ) as gemini: 
        while True:
            print(gemini.ask(input("> ")))