# -*- coding: utf-8 -*-
def t318006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t318006000_x24(flag1=3623, flag2=3621, flag3=3622, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    def WhilePaused():
        GiveSpEffectToSelfIf(CheckSpecificPersonTalkHasEnded(0) and GetEventFlag(3631), 9620)
    Quit()

def t318006000_1000():
    """State 0,2,3"""
    assert t318006000_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t318006000_1001():
    """State 0,2,3"""
    assert t318006000_x1()
    """State 1"""
    EndMachine(1001)
    Quit()

def t318006000_1101():
    """State 0,2,3"""
    assert t318006000_x2()
    """State 1"""
    EndMachine(1101)
    Quit()

def t318006000_1102():
    """State 0,2,3"""
    t318006000_x3()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t318006000_1103():
    """State 0,2,3"""
    assert t318006000_x4()
    """State 1"""
    EndMachine(1103)
    Quit()

def t318006000_2000():
    """State 0,2,3"""
    assert t318006000_x5(val6=10, z5=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t318006000_x0():
    """State 0,1"""
    if GetEventFlag(3625):
        """State 3"""
        assert t318006000_x6()
    elif GetEventFlag(3626):
        """State 4"""
        assert t318006000_x7()
    elif GetEventFlag(3627):
        """State 5"""
        assert t318006000_x8()
    elif GetEventFlag(3630):
        """State 6"""
        assert t318006000_x9()
    elif GetEventFlag(3631):
        """State 7"""
        assert t318006000_x10()
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t318006000_x1():
    """State 0,1"""
    if GetEventFlag(3630):
        """State 4"""
        """State 5"""
        pass
    elif not GetEventFlag(3631):
        """State 2,6"""
        # talk:31880300:"I had no choice."
        # talk:31880301:"Your death could have been much worse."
        assert t318006000_x49(text1=31880300, mode3=1)
    else:
        """State 3,7"""
        # talk:31882300:"How very unfortunate."
        # talk:31882301:"I did not take you for a fraud."
        assert t318006000_x49(text1=31882300, mode3=1)
    """State 8"""
    return 0

def t318006000_x2():
    """State 0"""
    if GetEventFlag(3630):
        """State 6"""
        """State 7"""
        pass
    elif not GetEventFlag(1043372711):
        """State 2,1"""
        SetEventFlag(1043372711, FlagState.On)
        if not GetEventFlag(3631):
            """State 4,12"""
            # talk:31880000:"Ugh."
            assert t318006000_x49(text1=31880000, mode3=1)
        else:
            """State 5,13"""
            # talk:31882000:"What's this?"
            assert t318006000_x49(text1=31882000, mode3=1)
    elif not GetEventFlag(1043372719):
        """State 8,9"""
        SetEventFlag(1043372719, FlagState.On)
        if not GetEventFlag(3631):
            """State 10,14"""
            # talk:31880100:"That will be quite enough."
            # talk:31880101:"What do you stand to gain by challenging me?"
            assert t318006000_x49(text1=31880100, mode3=1)
        else:
            """State 11,15"""
            # talk:31882100:"Well, this is peculiar."
            # talk:31882101:"Is this how you express contempt?"
            assert t318006000_x49(text1=31882100, mode3=1)
    else:
        """State 3"""
        pass
    """State 16"""
    return 0

def t318006000_x3():
    """State 0"""
    if GetEventFlag(3630):
        """State 11"""
        """State 12"""
        pass
    else:
        """State 2"""
        if not GetEventFlag(1043379255):
            """State 3,7"""
            SetEventFlag(1043379255, FlagState.On)
            """State 6"""
            SetEventFlag(1043372710, FlagState.On)
            if not GetEventFlag(3631):
                """State 9,13"""
                # talk:31880200:"Too late for you, eh?"
                # talk:31880201:"Well, if you've succumbed to cessblood..."
                # talk:31880202:"it's better that I finish you here."
                assert t318006000_x49(text1=31880200, mode3=1)
            else:
                """State 10,14"""
                # talk:31882200:"This, I did not expect."
                # talk:31882201:"But if you do not care for Lordship,"
                # talk:31882202:"I'm afraid you are of no use."
                assert t318006000_x49(text1=31882200, mode3=1)
        elif not GetEventFlag(1043372710):
            """State 4,8"""
            SetEventFlag(1043372710, FlagState.On)
        else:
            """State 5"""
            pass
    """State 1"""
    Quit()
    """Unused"""
    """State 15"""
    return 0

def t318006000_x4():
    """State 0,1"""
    if GetEventFlag(3630):
        """State 4"""
        """State 5"""
        pass
    elif not GetEventFlag(3631):
        """State 2,6"""
        # talk:31880500:"I must not die..."
        # talk:31880501:"until she is eradicated..."
        assert t318006000_x49(text1=31880500, mode3=1)
    else:
        """State 3,7"""
        # talk:31882400:"Shabriri is chaos incarnate. I cannot die."
        # talk:31882401:"Ahh, may chaos take the world!"
        def WhilePaused():
            GiveSpEffectToSelf(9600)
        assert t318006000_x49(text1=31882400, mode3=1) and (GetCurrentStateElapsedTime() > 60 or CheckSpecificPersonTalkHasEnded(0))
    """State 8"""
    return 0

def t318006000_x5(val6=10, z5=12):
    """State 0"""
    while True:
        """State 4"""
        if GetEventFlag(3627):
            """State 3,7"""
            call = t318006000_x16(val6=val6, z5=z5)
            if call.Done():
                break
            elif not GetEventFlag(3627):
                pass
        elif GetEventFlag(3630):
            """State 1,6"""
            call = t318006000_x11()
            if call.Done():
                break
            elif not GetEventFlag(3630):
                pass
        else:
            """State 2,5"""
            # actionbutton:6000:"Talk"
            call = t318006000_x18(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                                  flag4=6000)
            if call.Done():
                break
            elif GetEventFlag(3627) or GetEventFlag(3630):
                pass
    """State 8"""
    return 0

def t318006000_x6():
    """State 0,1"""
    if not GetEventFlag(1044389206):
        """State 2,6"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x17()
    elif not GetEventFlag(1044389208) and GetEventFlag(1044389211) and not GetEventFlag(1043360800):
        """State 3,7"""
        # talk:31801500:"One last word of warning."
        # talk:31801501:"Stay clear of Agheel Lake. A great dragon roosts there."
        # talk:31801502:"And it's as fearsome as it is majestic."
        # talk:31801503:"So, unless you're mad, or wish to be burned alive..."
        # talk:31801504:"stay clear of the lake."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x48(text2=31801500, mode4=1)
        """State 5"""
        SetEventFlag(1044389208, FlagState.On)
    else:
        """State 4,8"""
        # talk:31801600:"Be on your way."
        # talk:31801601:"Perhaps we will meet again, if fate permits."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x48(text2=31801600, mode4=1)
    """State 9"""
    return 0

def t318006000_x7():
    """State 0,1"""
    if not GetEventFlag(1043359258) and not GetEventFlag(1043360800):
        """State 2,5"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x12()
    elif not GetEventFlag(1043360800):
        """State 3,6"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x13()
    else:
        """State 4,7"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x14()
    """State 8"""
    return 0

def t318006000_x8():
    """State 0,1"""
    if not GetEventFlag(1035469206):
        """State 2,6"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x15()
    elif not GetEventFlag(1035469207):
        """State 3,7"""
        # talk:31804200:"Yes, I've been tracking Eleonora for quite some time."
        # talk:31804201:"She is the deadliest of all Bloody Fingers. She's felled many an old hand already."
        # talk:31804202:"But in spite of her cessblood zealotry, Eleonora is a proud knight."
        # talk:31804203:"If she comes for you, do not think twice. You must flee."
        # talk:31804204:"There is no shame in self-preservation."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x48(text2=31804200, mode4=1)
        """State 5"""
        SetEventFlag(1035469207, FlagState.On)
    else:
        """State 4,8"""
        # talk:31804300:"Be on your way."
        # talk:31804301:"Perhaps we will meet again, if fate permits."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t318006000_x48(text2=31804300, mode4=1)
    """State 9"""
    return 0

def t318006000_x9():
    """State 0,1"""
    # talk:31807000:"Eleonora, it seems I am no match for you."
    # talk:31807001:"But I've learned a thing or two myself, you see."
    # talk:31807002:"I've sliced the finger off."
    # talk:31807003:"Please, please, Eleonora, yield to the cessblood no longer."
    # talk:31807004:"Do not stain the immaculacy of your sword, your flesh, your fire..."
    def WhilePaused():
        RequestAnimation(90305, -1)
    def ExitPause():
        SetEventFlag(1039529205, FlagState.On)
    assert t318006000_x48(text2=31807000, mode4=1)
    """State 2"""
    return 0

def t318006000_x10():
    """State 0,1"""
    if not GetEventFlag(1049539205):
        """State 2,14"""
        # talk:31808000:"Finally, we meet."
        # talk:31808001:"The Tarnished, who would be Lord."
        # talk:31808002:"Oh my, why the long face?"
        # talk:31808003:"I fear that you were previously acquainted with this vessel."
        # talk:31808004:"Well, that is most unfortunate. For he is dead."
        # talk:31808005:"As for his flesh, he gave it to me, Shabriri."
        # talk:31808006:"I hope you can make your peace with that."
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t318006000_x48(text2=31808000, mode4=1)
        """State 8"""
        SetEventFlag(1049539205, FlagState.On)
    elif not GetEventFlag(1049539206) and not GetEventFlag(110):
        """State 3,15"""
        # talk:31808100:"You are about to sacrifice something precious."
        # talk:31808101:"The life of a fair maiden, that you would toss into the fiery forge."
        # talk:31808102:"Only so that you may be Lord."
        # talk:31808103:"What a horrible thing to ponder."
        # talk:31808104:"Your ascendency requires her sacrifice, whether she wishes it or not."
        # talk:31808105:"But how would the Lord, crowned so, be looked upon?"
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t318006000_x48(text2=31808100, mode4=1)
        """State 9"""
        SetEventFlag(1049539206, FlagState.On)
    elif not GetEventFlag(1049539207) and not GetEventFlag(110):
        """State 4,16"""
        # talk:31808200:"Chosen Tarnished and would-be Lord, dare to tread the path of true rigor."
        # talk:31808201:"Spare the poor girl, and singe your own flesh in her stead."
        # talk:31808202:"If you are prepared to show resolve,"
        # talk:31808203:"and attain Lordship through righteous hardship,"
        # talk:31808204:"then heed the words of I, Shabriri."
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t318006000_x48(text2=31808200, mode4=1)
        """State 10"""
        SetEventFlag(1049539207, FlagState.On)
    elif not GetEventFlag(1049539208) and not GetEventFlag(110):
        """State 5,17"""
        # talk:31808300:"Chosen Tarnished, and would-be Lord."
        # talk:31808301:"Descend into the depths, far below the Erdtree Capital."
        # talk:31808302:"Seek audience with the Three Fingers, and the flame of frenzy."
        # talk:31808303:"If you inherit the flame of frenzy, your flesh will serve as kindling,"
        # talk:31808304:"and the girl can be spared."
        # talk:31808305:"...setting you on the righteous path of lordship."
        # talk:31808306:"The path of the Lord of Chaos."
        # talk:31808307:"Burn the Erdtree to the ground,"
        # talk:31808308:"and incinerate all that divides and distinguishes."
        # talk:31808309:"Ahh, may chaos take the world!"
        # talk:31808310:"May chaos take the world!"
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t318006000_x48(text2=31808300, mode4=1)
        """State 11"""
        SetEventFlag(1049539208, FlagState.On)
    elif not GetEventFlag(1049539209) and not GetEventFlag(35000500):
        """State 6,18"""
        # talk:31808400:"Chosen Tarnished, and would-be Lord."
        # talk:31808401:"Descend into the depths, far below the Erdtree Capital."
        # talk:31808402:"Seek audience with the Three Fingers, and the flame of frenzy."
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t318006000_x48(text2=31808400, mode4=1)
        """State 12"""
        SetEventFlag(1049539209, FlagState.On)
    else:
        """State 7,19"""
        # talk:31808500:"Burn the Erdtree to the ground,"
        # talk:31808501:"and incinerate all that divides and distinguishes."
        # talk:31808502:"Ahh, may chaos take the world!"
        # talk:31808503:"May chaos take the world!"
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t318006000_x48(text2=31808500, mode4=1)
        """State 13"""
        SetEventFlag(1049539209, FlagState.Off)
    """State 20"""
    return 0

def t318006000_x11():
    """State 0,2"""
    # actionbutton:6000:"Talk"
    call = t318006000_x18(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000)
    if call.Done():
        """State 3"""
        return 0
    elif GetEventFlag(1039529205) or GetEventFlag(1039529206) or GetEventFlag(1039529207):
        """State 1"""
        Quit()

def t318006000_x12():
    """State 0,1"""
    if not GetEventFlag(1043359255):
        """State 2"""
        if not GetEventFlag(1043379260):
            """State 3,10"""
            # talk:31802400:"Ah, you must be the new Tarnished."
            # talk:31802401:"You'd do well to steer clear of Agheel Lake, fledgling. A dragon roosts there..."
            # talk:31802402:"And it's as fearsome as it is majestic."
            # talk:31802403:"So, unless you're mad, or wish to be burned alive..."
            # talk:31802404:"stay clear of the lake."
            assert t318006000_x48(text2=31802400, mode4=1)
            """State 7"""
            SetEventFlag(1043379260, FlagState.On)
        elif not GetEventFlag(1044389208):
            """State 4,11"""
            # talk:31802000:"Well, we meet again."
            # talk:31802001:"Beware. A great dragon roosts at Agheel Lake."
            # talk:31802002:"And it's as fearsome as it is majestic."
            # talk:31802003:"So, unless you're mad, or wish to be burned alive..."
            # talk:31802004:"stay clear of the lake."
            assert t318006000_x48(text2=31802000, mode4=1)
        else:
            """State 5,12"""
            # talk:31802100:"Hmm, I gave you fair warning."
            # talk:31802101:"To stay clear of Agheel Lake, a known dragon roost."
            # talk:31802102:"Don't be a fool. Turn back, before it's too late."
            assert t318006000_x48(text2=31802100, mode4=1)
        """State 8"""
        SetEventFlag(1043359255, FlagState.On)
        """State 9"""
        SetEventFlag(1043359252, FlagState.On)
    else:
        """State 6,13"""
        # talk:31802200:"Don't be a fool. Turn back, before it's too late."
        assert t318006000_x48(text2=31802200, mode4=1)
    """State 14"""
    return 0

def t318006000_x13():
    """State 0,1"""
    if not GetEventFlag(1043359256):
        """State 2"""
        if not GetEventFlag(1043379260):
            """State 4,9"""
            # talk:31802700:"Ah, you must be the new Tarnished."
            # talk:31802701:"And quite the fool, by the look of it."
            # talk:31802702:"Picking a fight with a dragon? Hah."
            # talk:31802703:"Well, I can tell you want to see it through."
            # talk:31802704:"Seems I'm forever crossing paths with hotheads like you."
            assert t318006000_x48(text2=31802700, mode4=1)
        else:
            """State 5,10"""
            # talk:31802500:"You bloody halfwit."
            # talk:31802501:"Picking a fight with a dragon?"
            # talk:31802502:"Well, I can tell you want to see it through."
            # talk:31802503:"Seems I'm forever crossing paths with hotheads like you."
            assert t318006000_x48(text2=31802500, mode4=1)
        """State 6"""
        SetEventFlag(1043379260, FlagState.On)
        """State 7"""
        SetEventFlag(1043359256, FlagState.On)
        """State 8"""
        SetEventFlag(1043359252, FlagState.On)
    else:
        """State 3,11"""
        # talk:31802800:"I can tell you want to see it through."
        # talk:31802801:"Fools will be fools. Fight all the dragons you like."
        assert t318006000_x48(text2=31802800, mode4=1)
    """State 12"""
    return 0

def t318006000_x14():
    """State 0,1"""
    if not GetEventFlag(1043359257):
        """State 2"""
        if not GetEventFlag(1043379260) and not GetEventFlag(1043369201):
            """State 4,15"""
            # talk:31803500:"Ah, you must be the new Tarnished."
            # talk:31803501:"Beautiful work, felling that dragon."
            # talk:31803502:"And as such, there's something you might like to know."
            # talk:31803503:"That heart you brought back. It's used in Dragon Communion."
            # talk:31803504:"If you should find yourself overcome by hunger for the heart, yearning for its strength,"
            # talk:31803505:"then seek the decrepit church on the little island off the western coast."
            assert t318006000_x48(text2=31803500, mode4=1)
            """State 8"""
            Label('L0')
            SetEventFlag(1043379260, FlagState.On)
        elif not GetEventFlag(1043379260) and GetEventFlag(1043369201):
            """State 5,11"""
            # talk:31803400:"Ah, you must be the new Tarnished."
            # talk:31803401:"That was my first dragon hunt in quite a while."
            # talk:31803402:"Paired up with a hothead like you, it was just like old times."
            # talk:31803403:"Now that you've so impressively felled that dragon, there's something you should know."
            # talk:31803404:"The heart you brought back. It's used in Dragon Communion."
            # talk:31803405:"If you should find yourself overcome by hunger for the heart, yearning for its strength,"
            # talk:31803406:"then seek the decrepit church on the little island off the western coast."
            assert t318006000_x48(text2=31803400, mode4=1)
            Goto('L0')
        elif GetEventFlag(1043379260) and not GetEventFlag(1043369201):
            """State 6,14"""
            # talk:31803200:"Beautiful work, felling that dragon."
            # talk:31803201:"And as such, there's something you might like to know."
            # talk:31803202:"That heart you brought back. It's used in Dragon Communion."
            # talk:31803203:"If you should find yourself overcome by hunger for the heart, yearning for its strength,"
            # talk:31803204:"then seek the decrepit church on the little island off the western coast."
            assert t318006000_x48(text2=31803200, mode4=1)
        else:
            """State 7,12"""
            # talk:31803000:"There you are. That was my first dragon hunt in quite some time."
            # talk:31803001:"Paired up with a hothead like you, it was just like old times."
            # talk:31803002:"Now that you've so impressively felled that dragon, there's something you should know."
            # talk:31803003:"That heart you brought back. It's used in Dragon Communion."
            # talk:31803004:"If you should find yourself overcome by hunger for the heart, yearning for its strength,"
            # talk:31803005:"then seek the decrepit church on the little island off the western coast."
            assert t318006000_x48(text2=31803000, mode4=1)
        """State 9"""
        SetEventFlag(1043359257, FlagState.On)
        """State 10"""
        SetEventFlag(1043359252, FlagState.On)
    else:
        """State 3,13"""
        # talk:31803100:"You must not forget, though."
        # talk:31803101:"Those who partake in Dragon Communion will one day shed their humanity."
        # talk:31803102:"Their hunger for dragon, their yearning, only worsens."
        # talk:31803103:"Until the floodgates burst, unleashing eternal torment."
        # talk:31803104:"The strength of a mighty dragon. Magnificent, but deadly."
        # talk:31803105:"It's no surprise that Dragon Communion is ruinous."
        assert t318006000_x48(text2=31803100, mode4=1)
    """State 16"""
    return 0

def t318006000_x15():
    """State 0,2"""
    # talk:31804000:"Ah, oh, it's you. Thanks for your help there."
    # talk:31804001:"That Bloody Finger was a thorn in my side. And now I'm finally rid of him."
    # talk:31804002:"Here's a token of thanks. Please, take it."
    assert t318006000_x48(text2=31804000, mode4=1)
    """State 1"""
    SetEventFlag(1035469206, FlagState.On)
    """State 4"""
    # lot:101610:Smithing Stone [5]
    assert t318006000_x21(lot1=101610)
    """State 3"""
    # talk:31804100:"I may not have much time."
    # talk:31804101:"I'm dying to see you, Eleonora... Violet Bloody Finger..."
    assert t318006000_x48(text2=31804100, mode4=1)
    """State 5"""
    return 0

def t318006000_x16(val6=10, z5=12):
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        call = t318006000_x18(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                              flag4=6000)
        if call.Done():
            break
        elif not GetEventFlag(1035469208) and GetDistanceToPlayer() < val6:
            """State 1,2"""
            SetEventFlag(1035469208, FlagState.On)
            """State 4"""
            # talk:31803300:"..."
            # talk:31803301:"Wretched worms, leave me be..."
            # talk:31803302:" "
            assert t318006000_x49(text1=31803300, mode3=1)
    """State 5"""
    return 0

def t318006000_x17():
    """State 0,1"""
    if not GetEventFlag(1043379260) and GetEventFlag(1043379262):
        """State 2,10"""
        # talk:31801000:"Just joining the fray, Tarnished?"
        # talk:31801001:"Well, you fought Nerijus and survived. That alone deserves commendation."
        # talk:31801002:"I am Yura. Hunter of Bloody Fingers."
        # talk:31801003:"Tarnished held in thrall by cessblood. Zealots who stalk their own."
        # talk:31801004:"If you stay the path, you are certain to face more of them."
        # talk:31801005:"Just remember. No kinship with their ilk remains. Their madness precludes it."
        # talk:31801006:"Don't let your emotions stay your blade."
        assert t318006000_x48(text2=31801000, mode4=1)
        """State 4"""
        Label('L0')
        SetEventFlag(1043379260, FlagState.On)
        """State 5"""
        SetEventFlag(1044389211, FlagState.On)
    elif not GetEventFlag(1043379260) and not GetEventFlag(1043379262):
        """State 7,12"""
        # talk:31801010:"Just joining the fray, Tarnished?"
        # talk:31801011:"Well, you fought Nerijus and made good your escape. Fortune favours you, it seems."
        # talk:31801012:"I am Yura. Hunter of Bloody Fingers."
        # talk:31801013:"Tarnished held in thrall by cessblood. Zealots who stalk their own."
        # talk:31801014:"If you stay the path, you are certain to face more of them."
        # talk:31801015:"Just remember. No kinship with their ilk remains. Their madness precludes it."
        # talk:31801016:"Don't let your emotions stay your blade."
        assert t318006000_x48(text2=31801010, mode4=1)
        Goto('L0')
    elif GetEventFlag(1043379260) and GetEventFlag(1043379262):
        """State 3,11"""
        # talk:31802300:"Ah, we meet again."
        # talk:31802301:"To have fought Nerijus and lived, you must have seen your share of battle."
        # talk:31802302:"I am Yura, as you might recall, hunter of Bloody Fingers."
        # talk:31802303:"Tarnished held in thrall by cessblood. Zealots who stalk their own."
        # talk:31802304:"If you stay the path, you are certain to face more of them."
        # talk:31802305:"Just remember. No kinship with their ilk remains. Their madness precludes it."
        # talk:31802306:"Don't let your emotions stay your blade."
        assert t318006000_x48(text2=31802300, mode4=1)
    else:
        """State 8,13"""
        # talk:31802310:"Ah, we meet again."
        # talk:31802311:"To have fought Nerijus and escaped, fortune must smile upon you indeed."
        # talk:31802312:"I am Yura, as you might recall, hunter of Bloody Fingers."
        # talk:31802313:"Tarnished held in thrall by cessblood. Zealots who stalk their own."
        # talk:31802314:"If you stay the path, you are certain to face more of them."
        # talk:31802315:"Just remember. No kinship with their ilk remains. Their madness precludes it."
        # talk:31802316:"Don't let your emotions stay your blade."
        assert t318006000_x48(text2=31802310, mode4=1)
    """State 6"""
    SetEventFlag(1044389206, FlagState.On)
    """State 9"""
    SetEventFlag(1044389202, FlagState.On)
    """State 14"""
    return 0

def t318006000_x18(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert GetEventFlag(flag5) or GetEventFlag(flag9) or GetEventFlag(flag10) or GetEventFlag(flag11) or GetEventFlag(flag12)
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag9) and not GetEventFlag(flag10)
            and not GetEventFlag(flag11) and not GetEventFlag(flag12))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t318006000_x19():
    """State 0,1"""
    if not CheckSpecificPersonTalkHasEnded(0):
        """State 7"""
        ClearTalkProgressData()
        StopEventAnimWithoutForcingConversationEnd(0)
        """State 6"""
        ReportConversationEndToHavokBehavior()
    else:
        pass
    """State 2"""
    if CheckSpecificPersonGenericDialogIsOpen(0):
        """State 3"""
        ForceCloseGenericDialog()
    else:
        pass
    """State 4"""
    if CheckSpecificPersonMenuIsOpen(-1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0):
        """State 5"""
        ForceCloseMenu()
    else:
        pass
    """State 8"""
    return 0

def t318006000_x20():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t318006000_x21(lot1=101610):
    """State 0,1"""
    # lot:101610:Smithing Stone [5]
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t318006000_x22(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t318006000_x38()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t318006000_x19()
    else:
        """State 4,7"""
        call = t318006000_x51()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t318006000_x19()
    """State 9"""
    return 0

def t318006000_x23():
    """State 0,1"""
    assert t318006000_x19()
    """State 2"""
    return 0

def t318006000_x24(flag1=3623, flag2=3621, flag3=3622, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t318006000_x41(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t318006000_x40()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t318006000_x25(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t318006000_x28(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t318006000_x32(val1=val1, z1=z1)
            def WhilePaused():
                ChangeCameraIf(GetDistanceToPlayer() > 2.5, -1)
                RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
                GiveSpEffectToPlayer(9640)
                SetLookAtEntityForTalkIf(mode1 == 1, -1, 0)
                SetLookAtEntityForTalkIf(mode2 == 1, 0, -1)
            def ExitPause():
                ChangeCamera(-1)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif IsAttackedBySomeone() and not DoesSelfHaveSpEffect(9626) and not DoesSelfHaveSpEffect(9627):
            pass
        elif GetEventFlag(flag8):
            Goto('L0')
        elif GetEventFlag(flag6) and not GetEventFlag(flag7) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t318006000_x34(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t318006000_x45() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t318006000_x30(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t318006000_x26(val2=10, val3=12):
    """State 0,1"""
    call = t318006000_x36(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t318006000_x22(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t318006000_x27(flag1=3623, val2=10, val3=12):
    """State 0,8"""
    assert t318006000_x53()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t318006000_x39()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t318006000_x19()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t318006000_x28(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t318006000_x29(machine1=2000, val7=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t318006000_x18(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000,
                flag12=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t318006000_x29(machine1=_, val7=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val7
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t318006000_x30(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t318006000_x19()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t318006000_x31()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t318006000_x46()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t318006000_x31():
    """State 0,1"""
    assert t318006000_x29(machine1=1101, val7=1101)
    """State 2"""
    return 0

def t318006000_x32(val1=5, z1=1):
    """State 0,2"""
    assert t318006000_x42()
    """State 1"""
    call = t318006000_x33()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t318006000_x44()
    """State 4"""
    return 0

def t318006000_x33():
    """State 0,1"""
    assert t318006000_x29(machine1=1000, val7=1000)
    """State 2"""
    return 0

def t318006000_x34(val5=12):
    """State 0,1"""
    call = t318006000_x35()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t318006000_x45()
    """State 3"""
    return 0

def t318006000_x35():
    """State 0,1"""
    assert t318006000_x29(machine1=1100, val7=1100)
    """State 2"""
    return 0

def t318006000_x36(val2=10, val3=12):
    """State 0,5"""
    assert t318006000_x53()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t318006000_x37()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t318006000_x47()
    """Unused"""
    """State 6"""
    return 0

def t318006000_x37():
    """State 0,2"""
    call = t318006000_x29(machine1=1102, val7=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t318006000_x38():
    """State 0,1"""
    assert t318006000_x29(machine1=1001, val7=1001)
    """State 2"""
    return 0

def t318006000_x39():
    """State 0,1"""
    assert t318006000_x29(machine1=1103, val7=1103)
    """State 2"""
    return 0

def t318006000_x40():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t318006000_x41(flag1=3623, flag2=3621, flag3=3622, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t318006000_x25(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t318006000_x27(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t318006000_x26(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t318006000_x52() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t318006000_x42():
    """State 0,1"""
    assert t318006000_x43()
    """State 2"""
    return 0

def t318006000_x43():
    """State 0,1"""
    assert t318006000_x29(machine1=1104, val7=1104)
    """State 2"""
    return 0

def t318006000_x44():
    """State 0,1"""
    call = t318006000_x29(machine1=1201, val7=1201)
    if call.Get() == 1:
        """State 2"""
        assert t318006000_x23()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t318006000_x45():
    """State 0,1"""
    call = t318006000_x29(machine1=1300, val7=1300)
    if call.Get() == 1:
        """State 2"""
        assert t318006000_x23()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t318006000_x46():
    """State 0,1"""
    call = t318006000_x29(machine1=1301, val7=1301)
    if call.Get() == 1:
        """State 2"""
        assert t318006000_x23()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t318006000_x47():
    """State 0,1"""
    call = t318006000_x29(machine1=1302, val7=1302)
    if call.Get() == 1:
        """State 2"""
        assert t318006000_x23()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t318006000_x48(text2=_, mode4=1):
    """State 0,4"""
    assert t318006000_x20() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t318006000_x49(text1=_, mode3=1):
    """State 0,4"""
    assert t318006000_x50() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t318006000_x50():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t318006000_x51():
    """State 0,1"""
    assert t318006000_x29(machine1=1002, val7=1002)
    """State 2"""
    return 0

def t318006000_x52():
    """State 0,1"""
    assert t318006000_x19()
    """State 2"""
    return 0

def t318006000_x53():
    """State 0,1"""
    if CheckSpecificPersonGenericDialogIsOpen(0):
        """State 2"""
        ForceCloseGenericDialog()
    else:
        pass
    """State 3"""
    if CheckSpecificPersonMenuIsOpen(-1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0):
        """State 4"""
        ForceCloseMenu()
    else:
        pass
    """State 5"""
    return 0

