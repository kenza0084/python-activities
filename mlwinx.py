import requests

# This function will pass your text to the machine learning model
# and return the top result with the highest confidence
def classify(text):
    key = "2e4a55d0-e4c1-11f0-9477-3341b2af5505a0a80666-2e28-4d08-8291-683bf16bd0d2"
    url = "https://machinelearningforkids.co.uk/api/scratch/"+ key + "/classify"

    response = requests.get(url, params={ "data" : text })

    if response.ok:
        responseData = response.json()
        topMatch = responseData[0]
        return topMatch
    else:
        response.raise_for_status()

def answer_question():
    question = input("How can i help you?")
    answer = classify(question)
    answerclass = answer["class_name"]
    confidence=answer["confidence"]
    if confidence < 90:
        print(' i dont understand ask me something else')
    if answerclass=='number_of_seasons':
        print ("The Winx Club has 8 seasons in total as of my knowledge cutoff in January 2025. The series had an impressive run from 2004 to 2019, making it one of the longest-running animated series about magical fairies. Season 8 was the most recent season released, concluding the adventures of the Winx fairies after 15 years of storytelling. Each season typically featured around 26 episodes, though this varied, giving fans plenty of content to enjoy over the years.")
    elif answerclass=='country':
        print ("Winx Club originates from Italy, where it was created by the talented Italian animator Iginio Straffi. The series was produced by Rainbow S.p.A., an Italian animation studio based in Italy. Despite its Italian origins, the show achieved massive international success and was dubbed into numerous languages, making it popular worldwide. The Italian influence can be seen in the show's art style, fashion-forward character designs, and storytelling approach, which helped set it apart from other animated series of its time.")
    elif answerclass=='character':
        print ("The main Winx fairies are a diverse group of magical girls, each with unique powers and personalities. The core group includes Bloom, the Fairy of the Dragon Flame who serves as the main protagonist; Stella, the Fairy of the Shining Sun who loves fashion; Flora, the gentle Fairy of Nature; Musa, the Fairy of Music with a passion for songs; Tecna, the logical Fairy of Technology; and Aisha (also known as Layla in some versions), the Fairy of Waves or Morphix who is athletic and strong. Later in the series, Roxy joins as the Fairy of Animals, making her the seventh member of the group. Together, these fairies form a close-knit friendship while attending the Alfea College for Fairies.")
    elif answerclass=='The_magical_transformations':
        print (" Throughout the series, the Winx fairies achieve numerous magical transformations that increase their powers and give them new abilities. The progression starts with the basic Winx form, then advances through Charmix, Enchantix, Believix, Harmonix, Sirenix, Bloomix, Mythix, Butterflix, Tynix, and Cosmix, among others depending on the season. Each transformation comes with its own unique aesthetic, powers, and requirements to achieve. Enchantix is often considered a fan favorite and represents a major milestone, as it is earned through great personal sacrifice. The underwater-themed transformations Harmonix and Sirenix gave the fairies special abilities to explore aquatic realms, while later transformations like Butterflix and Mythix introduced new magical dimensions and abilities.")
    elif answerclass=='The_villains':
        print ("The Winx fairies face numerous villains throughout the series, with varying levels of threat and complexity. The most recurring antagonists are the Trix, a trio of witches named Icy, Darcy, and Stormy, who appear in multiple seasons causing chaos. Other major villains include Lord Darkar in Season 2, who sought ultimate power; Valtor in Season 3, one of the most powerful and memorable villains who returns again in Season 8; the Wizards of the Black Circle in Season 4, who hunted Earth fairies; Tritannus in Season 5, who threatened the ocean realms; Selina alongside the Trix in Season 6; and Kalshara in Season 7. Each villain brought unique challenges and forced the Winx to grow stronger and work together.")
    elif answerclass=='The_Specialists':
        print (" The Specialists are a group of male heroes who attend Red Fountain, a school for warriors and heroes, and they frequently team up with the Winx fairies on their adventures. The main Specialists include Sky, who is Bloom's boyfriend and the Prince of Eraklyon; Brandon, Stella's loyal boyfriend; Riven, who has an on-and-off relationship with Musa; Timmy, the tech-savvy boyfriend of Tecna; and Helia, the artistic and poetic boyfriend of Flora. Aisha's romantic storyline is more complex as she was initially with Nabu, whose tragic fate deeply affected her, and later she had relationships with both Nex and Roy. The Specialists provide combat support, tactical assistance, and emotional support to the Winx throughout their magical battles.")

# CHANGE THIS to something you want your machine learning model to classify
demo = classify("where did they create winx")

label = demo["class_name"]
confidence = demo["confidence"]


# CHANGE THIS to do something different with the result
print ("result: '%s' with %d%% confidence" % (label, confidence))

while True:
    answer_question()