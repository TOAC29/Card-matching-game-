
from cmu_graphics import *
import copy, string, itertools, random
'''backgorund Image: freevectors.net'''
'''creative element: On top opf the background and theme pages, I also included a valentine mode, wich displays hearts, with arrows through them depending on the dimensions'''
import os;
import copy;

def onAppStart(app):
    app.width = 1000
    app.height = 600
    app.playScreenCounter = 0
    app.currentDims = [3, 3, 3]
    app.newDims = []
    app.tooManyDims = False
    app.tooFewDims = False
    app.mode = ['Letters', 'Standard', 'Special', 'Custom']
    app.themeStr = 'Letters'
    app.count1 = 0
    app.count2 = 0
    app.roundsLeft = 4
    app.timer = 0
    app.clickInside = False
    app.mouseX = 0
    app.mouseY = 0 
    app.letterHand = []
    app.selectedCards = []
    app.threeCorrect = None 
    app.selecting = True 
    app.foundSet = None 
    app.livesLeft = 2 
    app.hint = [] 
    app.gameOver = False 
    app.clickedBorder = False
    app.colorConvert = [['color', 'red', 'blue', 'green'],
                        ['shape', 'star', 'oval', 'triangle'],
                        ['num', 1, 2, 3],
                        ['tint', 0, 25, 100]]
                        
    app.specialList = [['color', 'orange','lightBlue', 'pink', 'purple'],
                       ['ShapePoints', 3, 4, 5, 6],
                       ['border', 0, 1, 2, 4]]
                       
    app.customList = [['color', 'red', 'black', 'purple', 'darkRed'],
                       ['star', 3, 4, 5, 6],
                       ['arrow', 1, 2, 3, 4],
                       ['arrowColor','pink','orange', 'green', 'lightBLue']]
                      
    baseDir = os.path.dirname(__file__)
    app.url  = os.path.join(baseDir, 'assets', 'rainbow.jpg')
    app.url2 = os.path.join(baseDir, 'assets', 'cards.png')


####################################################
# Code used by multiple screens
####################################################

def onKeyPressHelper(app, key):
    # Since every screen does the same thing on key presses, we can
    # write the main logic here and just have them call this helper fn
    # You should add/edit some code here...
    if   key == 'd': setActiveScreen('setDimsScreen')
    elif key == 't': setActiveScreen('setThemeScreen')
    elif key == '?': setActiveScreen('helpScreen')
    elif key == 'p': setActiveScreen('playScreen')

def drawScreenTitle(app, screenTitle):
    drawLabel('SuperSet!', app.width/2, 20, size=20, bold=True)
    drawLabel(screenTitle, app.width/2, 50, size=16, bold=True)
    # You will want to remove the following line:
    # imageWidth, imageHeight = getImageSize(app.background)
    

####################################################
# helpScreen
####################################################

def helpScreen_redrawAll(app):
    drawImage(app.url, app.width/2, app.height/2, align='center' )
    drawImage(app.url2, app.width/2, app.height/2 + 351, width = 280, height = 280, align='bottom')
    drawScreenTitle(app, 'Help Screen')
    drawLabel('Press p to play!',100, 100, size=20, align='left', bold=True)
    drawLabel('Press n to start new game',100, 120, size=20, align='left', bold=True)
    drawLabel('Press d to set dimensions (number of feautures and options)',100, 140, size=20, align='left', bold=True)
    drawLabel('Press t to set theme (how cards look)',100, 160, size=20, align='left', bold=True)
    drawLabel('Press ? to show help screen (this screen)',100, 180, size=20, align='left', bold=True)
    drawLabel('When playing, press h for hints',100, 200, size=20, align='left', bold=True)
    drawLine(100, 220, 900, 220)
    drawLabel('This game is the 112 project wich I hope I pass =)',100, 240, size=16, align='left', bold=True)
def helpScreen_onKeyPress(app, key):
    onKeyPressHelper(app, key)

####################################################
# setDimsScreen
####################################################

def setDimsScreen_onScreenActivate(app):
    print('''

********************************************
You just activated the setDims Screen!
You can put code here (in setDimsScreen_onScreenActivate)
to do something each time the user activates this screen.
********************************************
''')

def setDimsScreen_redrawAll(app):
    drawImage(app.url, app.width/2, app.height/2, align='center' )
    drawScreenTitle(app, 'Set Dimensions Screen')
    drawLabel(f'current dimensions {app.currentDims}',500, 100, size=20, bold=True)
    drawLabel('use digits 3-5 and backspace to type new dimensions', 500, 150, size=16)
    drawLabel('Press enter to set new dimensions', 500, 450, size=16 )
    drawLabel('You cannot enter dimensions wich sum is larger than 15', 500, 200, size=16)
    drawLabel('you cannot enter dimensions that has more than one 5', 500, 250, size=16)
    drawLabel(f'New dimensions {app.newDims}', 500, 500, size=20, bold = True)
    if app.tooManyDims == True: 
        drawLabel('Must have five or fewer features', 500, 350, size=16, fill='red')
    elif app.tooFewDims == True:
        drawLabel('Must have at least 2 features', 500, 350, size=16, fill='red')

   
        
    
def setDimsScreen_onKeyPress(app, key):
    # you will want to add some code here
    onKeyPressHelper(app, key)
    if key.isdigit() and 3<=int(key)<=5:
         app.newDims.append(int(key))
    if key == 'backspace':
        app.newDims = app.newDims[:-1]
    if key == 'enter':
        if 2 > len(app.newDims):
            app.tooFewDims = True
            app.tooManyDims = False
        elif len(app.newDims) > 5: 
            app.tooManyDims = True 
            app.tooFewDims = False
        else:
            app.tooManyDims = False 
            app.tooFewDims = False
        if 2 <= len(app.newDims) <= 5 and sum(app.newDims) <= 15 and app.newDims.count(5) <= 1:
            app.currentDims = copy.copy(app.newDims)
            restartGame(app)
            setActiveScreen('playScreen')
            
####################################################
# setThemeScreen
####################################################

def setThemeScreen_redrawAll(app):
    drawImage(app.url, app.width/2, app.height/2, align='center' )
    drawImage(app.url2, app.width/2, app.height/2 + 300, align='bottom')
    drawScreenTitle(app, 'Set Theme Screen')
    drawLabel(f'Current theme: {app.themeStr}',500, 100, size=16)
    
    if app.themeStr == 'Letters' or app.themeStr == '':
        color0 = 'red'
    else:
        color0 = 'black'
    if app.themeStr == 'Standard':
        color1 = 'red'
    else:
        color1 = 'black'
        
    if app.themeStr == 'Special':
        color2 = 'red'
    else: 
        color2 = 'black'
    if app.themeStr == 'Custom':
        color3 = 'red'
    else:
        color3 = 'black'
        
    drawLabel('Theme 0: Letters', 110, 180, size=16, fill=color0, align='left' )
    drawLabel('Theme 1: Standard', 110, 200, size=16, fill=color1,align='left' )
    drawLabel('Theme 2: Special', 110, 220, size= 16, fill=color2, align='left')
    drawLabel('Theme 3: Valentine', 110, 240, size=16, fill=color3, align='left')


def setThemeScreen_onKeyPress(app, key):
    onKeyPressHelper(app, key)
    if key =='0':
        app.themeStr = app.mode[0]
    elif key == '1':
        app.themeStr = app.mode[1]
    elif key == '2':
        app.themeStr = app.mode[2]
    elif key == '3':
        app.themeStr = app.mode[3]
    if key == 'up' or key =='right':
        app.count1 -= 1
        app.count1 %= 4
        app.themeStr = app.mode[app.count1] 
    if key == 'left' or key == 'down':
        app.count2 += 1
        app.count2 %= 4
        app.themeStr = app.mode[app.count2] 

####################################################
# playScreen
####################################################
def playScreen_onScreenActivate(app):
    restartGame(app)
    
def restartGame(app):
    app.letterHand, app.foundSet = getRandomBoardWithSet(app.currentDims, 8)
    app.selecting = True 
    app.selectedCards = []
    app.threeCorrect = None 
    app.gameOver = False
    app.timer = 0
    app.rotateAngle = [0, 0, 0, 0, 0, 0, 0, 0]
    app.livesLeft = 2 
    app.roundsLeft = 4 
                        
def restartRound(app):
    app.letterHand, app.foundSet = getRandomBoardWithSet(app.currentDims, 8)
    app.selectedCards = []
    app.threeCorrect = None 
    app.selecting = True 
    
    
def playScreen_redrawAll(app):
    is_incremented = False
    # drawscreens
    drawImage(app.url, app.width/2, app.height/2, align='center', opacity = 75 )
    if app.roundsLeft == 0:
        drawLabel('0          0', 500,200, size=40, bold=True, fill='green')
        drawLabel('+-______-+', 500,250, size=40, bold=True, fill='green')
        drawLabel('You win!!!', 500, 300, size=40, bold=True, fill='green')
        drawLabel(f'Your time: {app.timer}', 500, 350, size=35)
    elif app.gameOver == True and app.livesLeft == 0:
        drawLabel('(0)       (0)', 500, 200, size=40, bold=True, fill='red')
        drawLabel('___________', 500, 250, size=40, bold=True, fill='red')
        drawLabel('Whomp, Whomp....Game Over!', 500, 300, size=40, bold=True, fill='red')
        drawLabel('play Again', 500, 350, size=40, bold=True, fill='red')
        drawLabel('press n to start new game', 500, 400, size=20)
        drawLabel('___________', 500, 450, size=40, bold=True, fill='red')
    else:
        drawScreenTitle(app, 'Play Screen')
        drawLabel(f'Dims = {app.currentDims}', 60, 120, size=16, align='left')
        drawLabel(f'Theme = {app.themeStr}', 60, 140, size=16, align='left')
        drawLabel(f'Rounds left {app.roundsLeft}', 60, 160, size=16, align='left')
        drawLabel(f'Lives left {app.livesLeft}', 60, 180, size=16, align='left')
        drawLabel(f'Elapsed time = {app.timer}', 60, 200, size=16, align='left')
        y=0
        for i in range(8):
            dashesCheck = False
            x = i%4 * 170 + 200
            if i < 4:
                y = 170
            elif i >= 4:
                y = 395
            x0 = x + 120
            y0 = y + 180
            
            #drawing 
            drawRect(x, y, 120, 180, borderWidth = 6, dashes = False, border='black', fill=None)
            
            if app.themeStr == 'Standard' and len(app.currentDims) <= 4 and max(app.currentDims) == 3:
                num = 0
                is_incremented = True
                shape = None
                tint = 100 
                for index in range(len(app.letterHand[i])):
                    ordLetter = ord(app.letterHand[i][index]) - ord('A')
                    print(ordLetter)
                    if index == 0:
                        color = app.colorConvert[0][ordLetter + 1]
                    elif index == 1: 
                        shape = app.colorConvert[1][ordLetter + 1]
                    elif index == 2:
                        num = app.colorConvert[2][ordLetter + 1]
                    elif index == 3:
                        tint = app.colorConvert[3][ordLetter + 1]
                #shape drawing
                for n in range(num):
                    height = 180
                    cy =  y + height * (n + 0.5)/num
                    if shape == 'star':
                        if tint == 0:
                            drawStar(x + 60, cy, 20, 5, fill=color, opacity=0, borderWidth=4, border = color)
                            drawStar(x + 60, cy, 20, 5, fill=None, borderWidth=4, border = color)
                        elif tint == 25:
                            drawStar(x + 60, cy, 20, 5, fill=color, opacity=25, borderWidth=4, border = color)
                            drawStar(x + 60, cy, 20, 5, fill=None, borderWidth=4, border = color)
                        elif tint == 100:
                            drawStar(x + 60, cy, 20, 5, fill=color, opacity=100, borderWidth=4, border = color)
                            drawStar(x + 60, cy, 20, 5, fill=None, borderWidth=4, border = color)
                    elif shape == 'oval':
                        if tint == 0:
                            drawOval(x + 60, cy, 84, 42,fill=color, opacity=0, borderWidth=4, border = color)
                            drawOval(x + 60, cy, 84, 42,fill=None, borderWidth=4, border = color)
                        elif tint == 25:
                            drawOval(x + 60, cy, 84, 42,fill=color, opacity=25, borderWidth=4, border = color) 
                            drawOval(x + 60, cy, 84, 42,fill=None, borderWidth=4, border = color)
                        elif tint == 100:
                            drawOval(x + 60, cy, 84, 42,fill=color, opacity=100, borderWidth=4, border = color)
                            drawOval(x + 60, cy, 84, 42,fill=None, borderWidth=4, border = color)
                    elif shape == 'triangle':  
                        if tint == 0:
                            drawRegularPolygon(x + 60, cy, 20, 3,fill=color, opacity=0, borderWidth=4, border = color)  
                            drawRegularPolygon(x + 60, cy, 20, 3,fill=None, borderWidth=4, border = color)
                        elif tint == 25:
                            drawRegularPolygon(x + 60, cy, 20, 3,fill=color, opacity=25, borderWidth=4, border = color)
                            drawRegularPolygon(x + 60, cy, 20, 3,fill=None, borderWidth=4, border = color)
                        elif tint == 100:
                            drawRegularPolygon(x + 60, cy, 20, 3,fill=color, opacity=100, borderWidth=4, border = color)
                            drawRegularPolygon(x + 60, cy, 20, 3,fill=None, borderWidth=4, border = color)
            # #special theme     
            elif app.themeStr == 'Special' and max(app.currentDims) <= 4:
                border = 0
                shapePoints = 0
                for index in range(len(app.letterHand[i])):
                    angle = app.rotateAngle[i]
                    ordLetter = ord(app.letterHand[i][index]) - ord('A')
                    if index == 0:
                        color = app.specialList[0][ordLetter + 1]
                    elif index == 1: 
                        shapePoints = app.specialList[1][ordLetter + 1]
                    elif index == 2:
                        rotateSpeed = app.specialList[2][ordLetter + 1]
                    elif index == 3:
                        border = app.specialList[3][ordLetter + 1]
                if border == 0:
                    drawRegularPolygon(x + 60, y + 90, 40, shapePoints, fill=color, dashes=False, border='black', rotateAngle = angle)
                elif border == 1:
                    drawRegularPolygon(x + 60, y + 90, 40, shapePoints, fill=color, dashes=True, border='black', rotateAngle = angle)
                elif border == 2:    
                    drawRegularPolygon(x + 60, y + 90, 40, shapePoints, fill=color, border='black', rotateAngle = angle)
                elif border == 4:
                    drawRegularPolygon(x + 60, y + 90, 40, shapePoints, fill=color, border='black', rotateAngle = angle, borderWidth = 4)
            #Custom theme
            elif app.themeStr == 'Custom':
                arrow = 0
                arrowColor = None 
                for index in range(len(app.letterHand[i])):
                    angle = app.rotateAngle[i]
                    ordLetter = ord(app.letterHand[i][index]) - ord('A')
                    if index == 0:
                        color = app.customList[0][ordLetter + 1]
                    elif index == 1: 
                        star = app.customList[1][ordLetter + 1]
                    elif index == 2:
                        arrow = app.customList[2][ordLetter + 1]
                    elif index == 3:
                        arrowColor = app.customList[3][ordLetter + 1]
                for a in range(arrow):
                    drawLine(x+40, y+135, x+80, y+40, fill=arrowColor, lineWidth=3,rotateAngle=angle*a, arrowEnd=True)
                    drawOval(x+53, y+90, 19, 20, fill=color)
                    drawOval(x+67, y+90, 19, 20,fill=color)
                    drawRegularPolygon(x + 60, y+100, 20, 3, fill=color, rotateAngle=180)
                for s in range(star):
                    if star == 3:
                        drawStar(x+21, y+21, 15, 4, fill='blue')
                    if star == 4:    
                        drawStar(x+99, y+21, 15, 4, fill='blue')
                    if star == 5:    
                        drawStar(x+21, y+159, 15, 4, fill='blue')
                    if star == 6:    
                        drawStar(x+99, y+159, 15, 4, fill='blue')    


                   
            # letter Theme
            else:
                drawLabel(f'{app.letterHand[i]}', x + 60, y + 90, size=28)
                
                
            if app.letterHand[i] in app.selectedCards:
                if app.letterHand[i] in app.selectedCards and app.threeCorrect == True:
                    if is_incremented == True:
                        drawRect(x, y, 120, 180,borderWidth=6,border='white',fill=None)
                        drawRect(x, y, 120, 180, borderWidth = 6, border='green', dashes=True, fill=None)
                        drawLabel('Correct!', 500, 130, size=17, fill='green')
                        drawLabel('Press any key to start new round', 500, 150, size=17, fill='green')
                    else:
                        drawRect(x, y, 120, 180,borderWidth=6,border='white',fill=None)
                        drawRect(x, y, 120, 180, borderWidth = 6, border='green', dashes=True, fill=None)
                        drawLabel('Correct!', 500, 130, size=17, fill='green')
                        drawLabel('Press any key to start new round', 500, 150, size=17, fill='green')
                elif app.threeCorrect == False:
                    if is_incremented == True:
                        drawRect(x, y, 120, 180,borderWidth=6,border='white',fill=None)
                        drawRect(x, y, 120, 180, borderWidth = 6, border='red', dashes=True, fill=None)
                        drawLabel('Those cards do not form a set', 500, 130, fill='red', size=16)
                        drawLabel('Press the n key to continue', 500, 150, fill='red',size=16)
                    else:
                        drawRect(x, y, 120, 180,borderWidth=6,border='white',fill=None)
                        drawRect(x, y, 120, 180, borderWidth = 6, border='red', dashes=True, fill=None)
                        drawLabel('Those cards do not form a set', 500, 130, fill='red', size=16)
                        drawLabel('Press the n key to continue', 500, 150, fill='red',size=16)
                else:
                    if is_incremented == True:
                        drawRect(x, y, 120, 180,borderWidth=6,border='white',fill=None)
                        drawRect(x, y, 120, 180, borderWidth = 6, border='gold', dashes=True, fill=None)
                    else:
                        drawRect(x, y, 120, 180,borderWidth=6,border='white',fill=None)
                        drawRect(x, y, 120, 180, borderWidth = 6, border='gold', dashes=True, fill=None)
    
                    

        
def playScreen_onMousePress(app, mouseX, mouseY):
    if app.selecting:
        app.mouseX = mouseX 
        app.mouseY = mouseY
        for i in range(8):
            dashesCheck = False
            x = i%4 * 170 + 200
            if i < 4:
                y = 170
            elif i >= 4:
                y = 395
            x0 = x + 120
            y0 = y + 180
            if x <= app.mouseX and app.mouseX <= x0 and y <= app.mouseY and app.mouseY <= y0:
                if app.letterHand[i] not in app.selectedCards:
                    app.selectedCards.append(app.letterHand[i])
                else: 
                    app.selectedCards.remove(app.letterHand[i])
        checkThree(app)

# checks if thre    
def checkThree(app):
    if len(app.selectedCards) == 3 and not app.gameOver:
        app.selecting = False 
        if isSet(app.selectedCards):
            app.threeCorrect = True 
            app.roundsLeft -= 1 
           
        else:
            app.threeCorrect = False 
            app.livesLeft -= 1
            if app.livesLeft == 0:
                app.gameOver = True 
                
        
            

def playScreen_onKeyPress(app, key):
    if app.gameOver == True or app.roundsLeft == 0:
        restartGame(app)   
        return 
    
    if app.threeCorrect != None:
        restartRound(app)
        return 
    

    if key == 'h' and app.selecting and app.livesLeft != 0:
        app.timer += 15
        for i in range(len(app.selectedCards)):
            if app.selectedCards[i] not in app.foundSet: 
                app.selectedCards.pop(i)
                return
        for i in app.foundSet:
            if i not in app.selectedCards:
                app.selectedCards.append(i)
                checkThree(app)
                return

    if key == 'n':
        if not app.selecting:
            restartGame(app)
        if app.gameOver == True:
            restartGame(app)
               
    onKeyPressHelper(app, key)

def playScreen_onStep(app):
        app.playScreenCounter += 1
        if app.playScreenCounter % 30 == 0 and not app.gameOver and app.roundsLeft != 0:
            app.timer += 1
        for i in range(len(app.letterHand)):
            if len(app.letterHand[i]) >= 3:
                thirdLetter = app.letterHand[i][2]
                thirdNum = ord(thirdLetter) - ord('A') + 1
                app.rotateAngle[i] += thirdNum * 3
            else:
                app.rotateAngle[i] += 3
       

  

    

###############################################
# Functions copied from console-based app
###############################################

# Copy-Paste required code from console-based app here!
# Just copy your helper functions along with stringProduct() and
# combinations().  You do not need to copy the
# "Console-Based playSuperSet (for debugging)" section.
###############################################
# Functions supplied for you
###############################################

def stringProduct(L):
    # This helper function (which is extremely useful for makeSuperSetDeck)
    # is provided for students, since it uses some concepts we have not
    # yet covered.  This takes a list of strings and returns a list of
    # their product -- that is, a list of strings where the first character
    # is any letter from the first string, the second character is the any
    # letter from the second string, and so on.
    # For example:
    # stringProduct(['AB', 'CDE']) returns ['AC', 'AD', 'AE', 'BC', 'BD', 'BE']
    # Also:
    # stringProduct(['AB', 'CD', 'EFG']) returns ['ACE', 'ACF', 'ACG', 'ADE',
    #                                             'ADF', 'ADG', 'BCE', 'BCF',
    #                                             'BCG', 'BDE', 'BDF', 'BDG']   
    resultTuples = list(itertools.product(*L))
    resultStrings = [''.join(t) for t in resultTuples]
    return resultStrings

def combinations(L, n):
    # This helper function (which is extremely useful for findFirstSet)
    # is provided for students, since it uses some concepts we have not
    # yet covered.  
    # Given a list of values L and a non-negative integer n,
    # this function returns a list of all the possible lists
    # made up of any n values in L.
    # For example:
    # combinations(['A', 'B', 'C', 'D'], 2) returns:
    # [['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C'], ['B', 'D'], ['C', 'D']]
    # See how this is a list of all the possible lists made up of
    # any 2 values in L.
    # Also, order does not matter.  See how ['A', 'B'] is in the result
    # and so ['B', 'A'] is not.
    return [list(v) for v in itertools.combinations(L, n)]

###############################################
# Functions for you to write
###############################################

def allSame(L):
    # Returns True if all the values in the list L are equal and False
    # otherwise.  You may assume L is non-empty.
    # you write this!
    firstElement = L[0]
    for element in L[1:]:
        if element != firstElement:
            return False
    return True 
    

def allDiffer(L):
    # Returns True if all the values in the list L are different and False
    # otherwise.  You may assume L is non-empty.
    # you write this!
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if L[j] == L[i]:
                return False 
    return True 

def isSet(cards):
    # Given a list of cards, return True if those cards form a set,
    # and False otherwise.
    # Here you may assume the list of cards is non-empty and that each card
    # is a string of valid options from the same list of possible features.
    # Thus, just confirm that for every feature, every card either has the
    # same option or every card has a different option.
    # you write this!
    allFeature = []
    numCard = len(cards)
    numFeature = len(cards[0])
    for featureIndex in range(numFeature):
        allFeature = []
        for cardIndex in range(numCard):
            allFeature += cards[cardIndex][featureIndex]
            if allSame(allFeature) or allDiffer(allFeature):
                continue 
            else:
                return False
    
    return True
    
    
        
def makeSuperSetDeck(dims):
    # This generates all possible cards with the given dimensions
    # and returns them in a sorted list.
    # For example, consider makeSuperSetDeck([3,4]):
    # Here, there are two features:
    #     * feature0 has 3 features ('A', 'B', or 'C')
    #     * feature1 has 4 features ('A', 'B', 'C', or 'D')
    # Each card in the deck includes an option from each feature,
    # resulting in this deck:
    # ['AA', 'AB', 'AC', 'AD', 'BA', 'BB', 'BC', 'BD', 'CA', 'CB', 'CC', 'CD']
    # Thus, makeSuperSetDeck([3,4]) returns that list.
    # Hint: use stringProduct() here!
    # you write this!
    letterIndex = []
    tempStr = ''
    baseChar = ord('A')
    for feature in dims:
        for letter in range(feature):
            tempStr += chr(baseChar + letter)
        letterIndex.append(tempStr)
        tempStr = ''
    return stringProduct(letterIndex) 
    
    
    

    
def boardContainsSelection(board, selection):
    # helper function for checkSelectionIsSet()
    # Return True if every card in the selection (a list of cards) is
    # also on the board (another list of cards), and False otherwise.
    # you write this!
    for card in selection:
        if card not in board:
            return False 
    return False 

def checkSelectionIsSet(board, selection, cardsPerSet):
    # Given a board (a list of cards from the deck), a selection
    # (a non-empty list of cards on the board), and the cardsPerSet
    # (a positive number of cards required to make a set), return True
    # if the selection is legal and in fact forms a set.
    # Instead of returning False, return a string with a
    # description of why the selection is not a set, as such:
    # 1. If the board is empty, return 'Empty board!'
    if not board:
        return 'Empty board!'
    # 2. If the number of cards in the selection does not match the
    #    required number of cards in a set, return 'Wrong number of cards!'
    if len(selection) != cardsPerSet:
        return 'Wrong number of cards!'
    
    # 3. If any of the cards in the selection are not actually on the board,
    #    return 'Some of those cards are not on the board!'
    for card in selection:
        if card not in board:
            return 'Some of those cards are not on the board!'
    
    # 4. If any of the cards in the selection are duplicates,
    #    return 'Some of those cards are duplicates!'
    seen = []
    for card in selection:
        if card in seen:
            return 'Some of those cards are duplicates!' 
        seen.append(card)
    
    # 5. If the cards in the selection do not form a legal set,
    #    return 'Those cards do not form a set!'
    
    if not isSet(selection):
        return 'Those cards do not form a set!'
    
    return True
    
def findFirstSet(board, cardsPerSet):
    # helper function for dealUntilSetExists()
    # Given a possibly-empty board, and a positive number of cards per set,
    # loop over combinations(board, cardsPerSet) and return the
    # first list of cards that are on the board and form a set.  Return None
    # if there are no sets on the board.
    # Note that this function will be tested when we test dealUntilSetExists.
    # Hint: you will want to use the combinations() helper function
    # that we provided above.
    # you write this!
    for combo in combinations(board, cardsPerSet):
        if isSet(combo):
            return combo
    return None 

def dealUntilSetExists(deck, cardsPerSet):
    # Start with an empty board.
    # Keep adding cards from the top of the deck (that is, "dealing")
    # (without modifying the deck) to the board until
    # there is a set among the cards in the board.
    # Return a sorted list of just the cards that form that set.
    # Notes:
    #  1. This function does not deal a fixed number of cards.  It keeps
    #     dealing until it finds a set, no matter how many cards that requires.
    #  2. You can ignore the error case where the deck runs out
    #     of cards before a set is found -- that is, you should never return None.
    # Hint: findFirstSet will be useful here.
    # you write this!
    board = []
    newDeck = copy.copy(deck)
    while True:
        card = newDeck.pop(0)
        board.append(card)
        setInBoard = findFirstSet(board, cardsPerSet)
        if setInBoard != None:
            return sorted(setInBoard)

def getRandomBoardWithSet(dims, targetBoardSize):
    # Make a new SuperSet deck with the given dimensions,
    # then shuffle the deck, deal cards until a set is dealt.
    # Call that the foundSet.
    # Then, form a board starting with that set, and adding
    # more cards from the deck (that are not already in the set)
    # until the board is the given size.  Then sort and return it
    # in a tuple along with the foundSet.
    # Hint: to randomly shuffle a list L, do this:  random.shuffle(L),
    # which mutatingly shuffles (randomizes the order) of the list L.
    # you write this!
    
    deck = makeSuperSetDeck(dims)
    random.shuffle(deck)
    foundSet = dealUntilSetExists(deck, min(dims))
    board = []
    for element in foundSet:
         board.append(element)
    while len(board) < targetBoardSize:
        card = deck.pop(0)
        if card not in board:
            board.append(card)
    board.sort()
    return(board, foundSet)


####################################################
# main function
####################################################

def main():
    runAppWithScreens(initialScreen='helpScreen')

main()
