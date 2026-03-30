def chatbot():
    print("감정 챗봇입니다. (종료: exit)")
    
    while True:
        user_input = input("너: ")

        if user_input.lower() == "exit":
            print("챗봇: 안녕! 👋")
            break

        if "행복" in user_input or "좋아" in user_input:
            print("챗봇: 기분이 좋아 보여서 나도 기뻐 😊")
        
        elif "슬퍼" in user_input or "우울" in user_input:
            print("챗봇: 괜찮아? 힘들면 쉬어도 돼 💙")
        
        elif "화나" in user_input:
            print("챗봇: 왜 화났어? 이야기해줄래?")
        
        elif "공부" in user_input:
            print("챗봇: 힘들지만 조금만 더 해보자! 📚")
        
        else:
            print("챗봇: 조금 더 자세히 말해줄래?")

chatbot()