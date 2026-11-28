# -*- coding: utf-8 -*-
def t417152001_1():
    """State 0,1"""
    t417152001_x7()
    Quit()

def t417152001_x0():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t417152001_x1(text1=_, mode1=1):
    """State 0,4"""
    assert t417152001_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode1 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t417152001_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t417152001_x3():
    """State 0,2"""
    assert t417152001_x4()
    """State 1"""
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t417152001_x4():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(20012730) and not GetEventFlag(20019353):
            """State 2,6"""
            if not GetEventFlag(20019352):
                """State 7,20"""
                # talk:117280000:"I could not hope for a worthier foe."
                # talk:117280001:"This is our moment. Let's make it something to remember."
                assert t417152001_x5(text4=117280000, flag4=20019352, flag5=20019355, flag6=20012736)
            else:
                """State 8,19"""
                # talk:117290000:"I never could have imagined it."
                # talk:117290001:"That you might be the Erdtree's rightful lord."
                # talk:117290002:"Ha ha ha... Such as it is, this battle could not be more fitting."
                # talk:117290003:"For the birth of a new god, and the coming of a lord!"
                assert t417152001_x5(text4=117290000, flag4=20019353, flag5=20019355, flag6=20012736)
            """State 3"""
            SetEventFlag(20012730, FlagState.Off)
            continue
        elif GetEventFlag(20012731) and not GetEventFlag(20019354):
            """State 4,18"""
            # talk:117300000:"Thank you, Sir Ansbach."
            # talk:117300001:"The mere sight of your blade sets my heart aflutter."
            # talk:117300002:"All the more I yearn to crush it in my grasp!"
            assert t417152001_x5(text4=117300000, flag4=20019354, flag5=20019355, flag6=20012737)
            """State 5"""
            SetEventFlag(20012731, FlagState.Off)
            continue
        elif GetEventFlag(20012732):
            """State 9,21"""
            # talk:117270000:"I am the Redmane, Freyja."
            # talk:117270001:"The time has come."
            assert t417152001_x6(text3=117270000, flag3=20012738)
            """State 14"""
            SetEventFlag(20012732, FlagState.Off)
            continue
        elif GetEventFlag(20012733) and GetSelfHP() > 0.01:
            """State 10,24"""
            # talk:117310000:"There can only be one lord."
            # talk:117310001:"And you are not worthy."
            assert t417152001_x9(text1=117310000, flag1=20012739)
            """State 17"""
            SetEventFlag(20012733, FlagState.Off)
            continue
        elif GetEventFlag(20012734):
            """State 11,22"""
            # talk:117330000:"You were fine...in your part..."
            # talk:117330001:"Truly, a glorious battle...it was..."
            assert t417152001_x8(text2=117330000, flag2=20019350)
            """State 15"""
            SetEventFlag(20012734, FlagState.Off)
        elif GetEventFlag(20012735):
            """State 12,23"""
            # talk:117320000:"I offer this fight..."
            # talk:117320001:"To Miquella the Kind. And Rada..."
            assert t417152001_x8(text2=117320000, flag2=20019351)
            """State 16"""
            SetEventFlag(20012735, FlagState.Off)
        """State 13"""
        Quit()
    """Unused"""
    """State 25"""
    return 0

def t417152001_x5(text4=_, flag4=_, flag5=20019355, flag6=_):
    """State 0,2"""
    SetEventFlag(20019533, FlagState.On)
    """State 1"""
    SetEventFlag(flag4, FlagState.On)
    """State 6"""
    SetEventFlag(flag5, FlagState.On)
    """State 9"""
    assert t417152001_x1(text1=text4, mode1=1)
    """State 3"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 4"""
        pass
    elif GetSelfHP() < 0:
        """State 8"""
        pass
    """State 7"""
    SetEventFlag(flag6, FlagState.Off)
    """State 5"""
    SetEventFlag(20019533, FlagState.Off)
    """State 10"""
    return 0

def t417152001_x6(text3=117270000, flag3=20012738):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 7"""
    assert t417152001_x1(text1=text3, mode1=1)
    """State 4"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 3"""
        pass
    elif GetSelfHP() < 0:
        """State 6"""
        pass
    """State 5"""
    SetEventFlag(flag3, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 8"""
    return 0

def t417152001_x7():
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 1"""
        call = t417152001_x3()
        assert not GetEventFlag(7630)
        """State 2"""
        call = t417152001_x0()
        assert GetEventFlag(7630)
    """Unused"""
    """State 3"""
    return 0

def t417152001_x8(text2=_, flag2=_):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 6"""
    assert t417152001_x1(text1=text2, mode1=1)
    """State 4"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3,5"""
    SetEventFlag(flag2, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 7"""
    return 0

def t417152001_x9(text1=117310000, flag1=20012739):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 7"""
    assert t417152001_x1(text1=text1, mode1=1)
    """State 4"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 3"""
        pass
    elif GetSelfHP() < 0:
        """State 6"""
        pass
    """State 5"""
    SetEventFlag(flag1, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 8"""
    return 0

