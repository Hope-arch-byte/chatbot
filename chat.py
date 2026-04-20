import pandas as pd

# Load our health data
df = pd.read_csv('health_data.csv') #read_csv allows pandas to read your data

print("HealthBot: Hi! I'm a simple bot. Ask me about a symptom or say 'quit'.") #display every tym the app is run

while True: #this block run until a condition is met
    # 1. Get the user's input
    user_text = input("\nYou: ").lower() #.lower is used to change everything text into lowercase

    # 2. Check if they want to exit
    if user_text == "quit":
        print("HealthBot: Goodbye! Stay healthy.")
        break

    # 3. The "Librarian" Loop
    found_answer = False
    
    for index, row in df.iterrows(): #iterates thru the csv file word by word
        # Clean up the keywords from the CSV row
        keywords_list = str(row['Keywords']).split(',') #separates typed words
        
        # Check every keyword in that row
        for word in keywords_list:
            clean_word = word.strip().lower() #.strip used to remove spaces
            
            # If the keyword is inside the user's sentence
            if clean_word in user_text:
                print("HealthBot:", row['Response'])
                found_answer = True
                break # Stop looking at keywords for this row
        
        if found_answer:
            break # Stop looking at other rows since we found a match

    # 4. If we went through the whole CSV and found nothing
    if not found_answer:
        print("HealthBot: I don't know that one. Try asking about 'fever' or 'diet'.")
