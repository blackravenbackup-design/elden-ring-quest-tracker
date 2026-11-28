# -*- coding: utf-8 -*-
def t419152001_1():
    """State 0,1"""
    t419152001_x7()
    Quit()

def t419152001_x0():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t419152001_x1(text1=_, mode1=1):
    """State 0,4"""
    assert t419152001_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t419152001_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t419152001_x3():
    """State 0,2"""
    assert t419152001_x4()
    """State 1"""
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t419152001_x4():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(20012720) and not GetEventFlag(20012729):
            """State 2,6"""
            if not GetEventFlag(20012728):
                """State 7,16"""
                # talk:119180000:"I am deeply sorry. For doubting you."
                # talk:119180001:"I am here only to grant St. Trina's singular wish."
                # talk:119180002:"I will stop Miquella the Kind."
                # talk:119180003:"He will never become a god."
                assert t419152001_x5(text3=119180000, flag3=20012728, flag4=20019341, flag5=20012724)
            else:
                """State 8,15"""
                # talk:119190000:"Not the finest blade, nor the mightiest armour..."
                # talk:119190001:"will spare your life. From the poison of Thiollier."
                assert t419152001_x5(text3=119190000, flag3=20012729, flag4=20019341, flag5=20012724)
            """State 3"""
            SetEventFlag(20012720, FlagState.Off)
        elif GetEventFlag(20012721) and not GetEventFlag(20019340):
            """State 4,14"""
            # talk:119200000:"Sir Moore. I do not wish to fight you."
            # talk:119200001:"But I have new purpose I must see through."
            assert t419152001_x5(text3=119200000, flag3=20019340, flag4=20019341, flag5=20012725)
            """State 5"""
            SetEventFlag(20012721, FlagState.Off)
        elif GetEventFlag(20012722):
            """State 11,17"""
            # talk:119170000:"I am here to serve St. Trina, evermore."
            assert t419152001_x6(text2=119170000, flag2=20012726)
            """State 12"""
            SetEventFlag(20012722, FlagState.Off)
        elif GetEventFlag(20012723):
            """State 9,18"""
            # talk:119210000:"You have no understanding."
            # talk:119210001:"Of Kind Miquella. Of St. Trina's love..."
            assert t419152001_x8(text1=119210000, flag1=20012727)
            """State 13"""
            SetEventFlag(20012723, FlagState.Off)
            """State 10"""
            Quit()
    """Unused"""
    """State 19"""
    return 0

def t419152001_x5(text3=_, flag3=_, flag4=20019341, flag5=_):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 2"""
    SetEventFlag(flag3, FlagState.On)
    """State 6"""
    SetEventFlag(flag4, FlagState.On)
    """State 9"""
    assert t419152001_x1(text1=text3, mode1=1)
    """State 4"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 3"""
        pass
    elif GetSelfHP() < 0:
        """State 8"""
        pass
    """State 7"""
    SetEventFlag(flag5, FlagState.Off)
    """State 5"""
    SetEventFlag(20019533, FlagState.Off)
    """State 10"""
    return 0

def t419152001_x6(text2=119170000, flag2=20012726):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 7"""
    assert t419152001_x1(text1=text2, mode1=1)
    """State 4"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 3"""
        pass
    elif GetSelfHP() < 0:
        """State 6"""
        pass
    """State 5"""
    SetEventFlag(flag2, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 8"""
    return 0

def t419152001_x7():
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 1"""
        call = t419152001_x3()
        assert not GetEventFlag(7630)
        """State 2"""
        call = t419152001_x0()
        assert GetEventFlag(7630)
    """Unused"""
    """State 3"""
    return 0

def t419152001_x8(text1=119210000, flag1=20012727):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 6"""
    assert t419152001_x1(text1=text1, mode1=1)
    """State 4"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3,5"""
    SetEventFlag(flag1, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 7"""
    return 0

