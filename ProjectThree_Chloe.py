
# Project 3 -- Chloe Lirio

# TaskOne: word frequency counts – dictionary, list, and set (25 points)

import statistics


def taskOne():
    cleanedWords = []
    uniqueWords = {}
    
    inf = open('BlackHoles.txt', 'r')

    for line in inf:
        
        LinedWords = line.strip().split()
    
        for word in LinedWords:
            word = word.lower().strip('!@#$%^&*()_-+[]{}:;<>,./?')
            cleanedWords.append(word)

    print("total words: " + str(len(cleanedWords)) + "\n")
    
    for word in cleanedWords[:50]:
        print(word, end = ' ')
    print("\n------------------------------------\n")
    
    for word in cleanedWords:
        frequency = cleanedWords.count(word)
        uniqueWords.update({word : frequency})

    print(uniqueWords)
    
    uniqueWordCount = set(cleanedWords)

    print("\ntotal unique words in BlackHoles.txt is: " + str(len(uniqueWordCount)))

    FrequencyCounter = []
    print("\n------------------------------------\n")
    
    for word in cleanedWords:
        if (word.upper() == 'THE'):
            FrequencyCounter.append(word)

    print(f"'The' appears {str(len(FrequencyCounter))} times in the text")
    
    print("\n------------------------------------\n")

    noConjunctions = []
    cleanedWords.sort()

    del uniqueWords['a']
    del uniqueWords['an']
    del uniqueWords['to']
    del uniqueWords['in']
    del uniqueWords['at']
    # del uniqueWords['for'] No for in txt
    # del uniqueWords['and'] No and in txt
    # del uniqueWords['nor'] No nor in txt
    del uniqueWords['but'] 
    del uniqueWords['or']
    #del uniqueWords['yet'] No yet in txt
    del uniqueWords['so']


    line = ""
    counter = 0
    uniqueWordsKeys = list(uniqueWords.keys())
    uniqueWordsKeys.sort()
    

    while (counter) < len(uniqueWordsKeys):
        line += uniqueWordsKeys[counter]
        line += " "
        
        if (counter + 1) % 25 == 0:
            print(line)
            line = ""
        counter += 1

    if line != "":
        print(line)
        print()
        

   
    print(sorted(uniqueWordsKeys))
    print("\n------------------------------------\n")
    print(uniqueWords)
    print("\n------------------------------------\n")
    
    uniqueWordsTuple = tuple((uniqueWords.items()))
   
    frequents = tuple(sorted(uniqueWordsTuple, key=lambda uniqueWords: uniqueWords[1], reverse=True))
    frequents_20 = frequents[:20]
    print(str(len(frequents_20)) + " Most frequent words: " + str(frequents_20))
    


    inf.close()
    
    return '------------- (TASKONE) \n'



    
def setup(value,score):
    
    newDict = dict(zip(value,score))
    newTup = tuple(zip(value,score))
    
    newTupList = list(newTup)

    type(newDict)
    type(newTupList)

    
    return newDict, newTupList

def score_update(dictionary, stuName, nScore):

    for name in dictionary.keys():
        
        if name == stuName:
            key = name
            print("\nBefore: {" + str(key) + " : " + str(dictionary[key]) + "}")
            dictionary.update({stuName : nScore})
            print("\nAfter: {" + str(key) + " : " + str(dictionary[key]) + "}")
            
            return f"Done"
        
    else:

        return 

def get_stat(dictionary):


    
    sumS = 0
    average = 0
 
    
    
    sumS += sum(dictionary.values())

    average = sumS / len(dictionary)

    stan_dev = statistics.stdev(dictionary.values())

    highest_score = max(dictionary, key=dictionary.get)
    
    highest = (highest_score, dictionary[highest_score])

    print(f"\nAverage: {average:.2f} \nStandard Deviation: {stan_dev:.2f} \nThe highest value is: {highest}\n\n")

    return average,stan_dev,highest


def taskTwo():

    stars = ["Sirius","Polaris","Betelgeuse","Vega","Rigel",
             "Arcturus","Aldebaran","Procyon","Spica","Centauri",
             "Capella","Deneb","Orion","Stevenson","Castor",
             "Adhara","Shaula","Alpha","Altair","Danica"]
    
    lightyears = [8.6, 434.0, 548.0, 25.0, 848.0,
              36.7, 65.2, 11.5, 250.0, 4.37,
              43, 1412.0,240.0,18900.0,51.0,
              405.0,570.0,400.5,16.7,230.0]

    names = ["Andy", "Ben", "Cathy", "Dave", "Edward",
            "Fanny", "George", "Hana", "Jess", "Karen",
            "Nancy", "Pedro"]
    scores = [88, 92, 85, 76, 85, 96, 77, 82, 90, 72, 98, 82]

    studentDictionary, studentTuple = setup(names,scores)
    print("\nDictionary: " + str(studentDictionary))
    print("\nTuple: " + str(studentTuple))
    
    print("\n" + str(score_update(studentDictionary, "Pedro", 1000)))
    
    print("\n" + str(score_update(studentDictionary, "Wilbert", 90)))
    
    print(get_stat(studentDictionary))

    print('---------------------')

    starDictionary, starTuple = setup(stars,lightyears)
    print("\nDictionary: " + str(starDictionary))
    print("\nTuple: " + str(starTuple))


    print("\n" + str(score_update(starDictionary, "Orion", 16000)))
    
    print("\n" + str(score_update(starDictionary, "Omega", 90)))
    
    print(get_stat(starDictionary))

    
    
    return '-------------(TASKTWO)'
    


def main():

    print(taskOne())
    print(taskTwo())

    return f"finished!"

main()

'''
black holes are among the most mysterious cosmic objects much studied but not fully understood these objects arent really holes theyre huge concentrations of matter packed in to very tiny spaces a black hole is so dense that gravity at its surface the event horizon is strong enough that nothing 
------------------------------------

{'black': 5, 'holes': 4, 'are': 1, 'among': 1, 'the': 6, 'most': 1, 'mysterious': 1, 'cosmic': 1, 'objects': 2, 'much': 2, 'studied': 1, 'but': 1, 'not': 2, 'fully': 1, 'understood': 1, 'these': 1, 'arent': 1, 'really': 1, 'theyre': 1, 'huge': 1, 'concentrations': 1, 'of': 1, 'matter': 3, 'packed': 1, 'in': 1, 'to': 1, 'very': 1, 'tiny': 1, 'spaces': 1, 'a': 5, 'hole': 2, 'is': 4, 'so': 1, 'dense': 1, 'that': 5, 'gravity': 1, 'at': 2, 'its': 2, 'surface': 2, 'event': 3, 'horizon': 2, 'strong': 1, 'enough': 1, 'nothing': 1, 'even': 2, 'light': 1, 'can': 1, 'escape': 1, 'isnt': 1, 'like': 3, 'earths': 1, 'or': 1, 'suns': 1, 'boundary': 1, 'contains': 1, 'all': 1, 'make': 1, 'up': 1, 'there': 2, 'we': 1, 'dont': 1, 'know': 2, 'about': 2, 'what': 1, 'looks': 1, 'inside': 1, 'their': 1, 'horizons': 1, 'however': 1, 'lot': 1, 'scientists': 1, 'do': 1, 'an': 1, 'quite': 1, 'phenomemon': 1, 'night': 1}

total unique words in BlackHoles.txt is: 76

------------------------------------

'The' appears 6 times in the text

------------------------------------

about all among are arent black boundary can concentrations contains cosmic dense do dont earths enough escape even event fully gravity hole holes horizon horizons 
however huge inside is isnt its know light like looks lot make matter most much mysterious night not nothing objects of or packed phenomemon quite 
really scientists spaces strong studied suns surface that the their there these theyre tiny understood up very we what 
['about', 'all', 'among', 'are', 'arent', 'black', 'boundary', 'can', 'concentrations', 'contains', 'cosmic', 'dense', 'do', 'dont', 'earths', 'enough', 'escape', 'even', 'event', 'fully', 'gravity', 'hole', 'holes', 'horizon', 'horizons', 'however', 'huge', 'inside', 'is', 'isnt', 'its', 'know', 'light', 'like', 'looks', 'lot', 'make', 'matter', 'most', 'much', 'mysterious', 'night', 'not', 'nothing', 'objects', 'of', 'or', 'packed', 'phenomemon', 'quite', 'really', 'scientists', 'spaces', 'strong', 'studied', 'suns', 'surface', 'that', 'the', 'their', 'there', 'these', 'theyre', 'tiny', 'understood', 'up', 'very', 'we', 'what']

------------------------------------

{'black': 5, 'holes': 4, 'are': 1, 'among': 1, 'the': 6, 'most': 1, 'mysterious': 1, 'cosmic': 1, 'objects': 2, 'much': 2, 'studied': 1, 'not': 2, 'fully': 1, 'understood': 1, 'these': 1, 'arent': 1, 'really': 1, 'theyre': 1, 'huge': 1, 'concentrations': 1, 'of': 1, 'matter': 3, 'packed': 1, 'very': 1, 'tiny': 1, 'spaces': 1, 'hole': 2, 'is': 4, 'dense': 1, 'that': 5, 'gravity': 1, 'its': 2, 'surface': 2, 'event': 3, 'horizon': 2, 'strong': 1, 'enough': 1, 'nothing': 1, 'even': 2, 'light': 1, 'can': 1, 'escape': 1, 'isnt': 1, 'like': 3, 'earths': 1, 'or': 1, 'suns': 1, 'boundary': 1, 'contains': 1, 'all': 1, 'make': 1, 'up': 1, 'there': 2, 'we': 1, 'dont': 1, 'know': 2, 'about': 2, 'what': 1, 'looks': 1, 'inside': 1, 'their': 1, 'horizons': 1, 'however': 1, 'lot': 1, 'scientists': 1, 'do': 1, 'quite': 1, 'phenomemon': 1, 'night': 1}

------------------------------------

20 Most frequent words: (('the', 6), ('black', 5), ('that', 5), ('holes', 4), ('is', 4), ('matter', 3), ('event', 3), ('like', 3), ('objects', 2), ('much', 2), ('not', 2), ('hole', 2), ('its', 2), ('surface', 2), ('horizon', 2), ('even', 2), ('there', 2), ('know', 2), ('about', 2), ('are', 1))
------------- (TASKONE) 


Dictionary: {'Andy': 88, 'Ben': 92, 'Cathy': 85, 'Dave': 76, 'Edward': 85, 'Fanny': 96, 'George': 77, 'Hana': 82, 'Jess': 90, 'Karen': 72, 'Nancy': 98, 'Pedro': 82}

Tuple: (('Andy', 88), ('Ben', 92), ('Cathy', 85), ('Dave', 76), ('Edward', 85), ('Fanny', 96), ('George', 77), ('Hana', 82), ('Jess', 90), ('Karen', 72), ('Nancy', 98), ('Pedro', 82))

Before: {Pedro : 82}

After: {Pedro : 1000}

Done!

None

Highest value in the dictionary is: {Pedro : 1000}

Average: 161.75 
Standard Deviation: 264.10 

None
---------------------

Dictionary: {'Sirius': 8.6, 'Polaris': 434.0, 'Betelgeuse': 548.0, 'Vega': 25.0, 'Rigel': 848.0, 'Arcturus': 36.7, 'Aldebaran': 65.2, 'Procyon': 11.5, 'Spica': 250.0, 'Centauri': 4.37, 'Capella': 43, 'Deneb': 1412.0, 'Orion': 240.0, 'Stevenson': 18900.0, 'Castor': 51.0, 'Adhara': 405.0, 'Shaula': 570.0, 'Alpha': 400.5, 'Altair': 16.7, 'Danica': 230.0}

Tuple: (('Sirius', 8.6), ('Polaris', 434.0), ('Betelgeuse', 548.0), ('Vega', 25.0), ('Rigel', 848.0), ('Arcturus', 36.7), ('Aldebaran', 65.2), ('Procyon', 11.5), ('Spica', 250.0), ('Centauri', 4.37), ('Capella', 43), ('Deneb', 1412.0), ('Orion', 240.0), ('Stevenson', 18900.0), ('Castor', 51.0), ('Adhara', 405.0), ('Shaula', 570.0), ('Alpha', 400.5), ('Altair', 16.7), ('Danica', 230.0))

Before: {Orion : 240.0}

After: {Orion : 16000}

Done!

None

Highest value in the dictionary is: {Stevenson : 18900.0}

Average: 2012.9785 
Standard Deviation: 5312.08 

None
-------------(TASKTWO)

'''
    
