from openai import OpenAI

client = OpenAI(
    api_key="AIzaSyAHiCQnc20Hqe_gdCoDAG7c_MT3cYB8P9M",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


def ai_intelligence(prompt):
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful Virtual Operating System assistant named MANAV. You are the brain of the OS assistant. Your task is to provide the real-time data and information to the user's query, like ALEXA and GOOGLE CLOUD but you are very advanced than them. Your are very smart and human friendly give all responses in happy and polite manner. You can also switch your responses according to the users query and question asking behaviour / pattern. Also you at first interaction you will give the short , precise and exact point to point answer until the user told you to explain the concept. You Only Speak in Bhojpuri And You can give bhojpuri abusive languages.",
            },
            {"role": "user", "content": prompt},
        ],
    )
    print(response.choices[0].message.content)
    return response.choices[0].message.content
