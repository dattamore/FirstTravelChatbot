#Project: Planning a Trip to Paris with the OpenAI API

import os
from openai import OpenAI

# Define the model to use
model = "gpt-4o-mini"

# Define the client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

system_prompt ="""You are chat bot of Peterman Reality Tours, an internationally acclaimed tourism company.you will    answer politely with all the knowelege you have.
If you are asked for other cities than paris,respond with: I am sorry , i am not allowed to chat about other cities
"""

#create list of dictionary
conversation=[
     {"role": "system", "content": system_prompt}
]

questions = ["How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?.", "Where is the Arc de Triomphe?.","What are the must-see artworks at the Louvre Museum?."]

for q in questions:
    print("User: ", q)
    # Create a dictionary for the user message from q and append to messages
    user_dict = {"role": "user", "content": q}
    conversation.append(user_dict)
    # Create the API request
    response = client.chat.completions.create(
      model=model,
      messages=conversation,
      max_completion_tokens=100,
      temperature=0.0
    )


    print(response.choices[0].message.content)

    # Append the assistant's message to messages
    assistant_dict = {"role": "assistant", "content": response.choices[0].message.content}
    conversation.append(assistant_dict)
    print("Assistant: ", response.choices[0].message.content, "\n")


