# -*- coding: utf-8 -*-
def t414152001_1():
    """State 0,1"""
    t414152001_x7()
    Quit()

def t414152001_x0():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t414152001_x1(text1=_, mode1=1):
    """State 0,4"""
    assert t414152001_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t414152001_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t414152001_x3():
    """State 0,2"""
    assert t414152001_x4()
    """State 1"""
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t414152001_x4():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(20012743) and GetSelfHP() > 0.01:
            """State 2,17"""
            # talk:114170000:"Your lord is slain."
            # talk:114170001:"And you are next, Marika."
            assert t414152001_x6(text2=114170000, flag2=20012748)
            """State 14"""
            SetEventFlag(20012743, FlagState.Off)
        elif GetEventFlag(20012744):
            """State 3,19"""
            # talk:114180000:"O Miquella..."
            # talk:114180001:"Please...redeem our...clan..."
            assert t414152001_x8(text1=114180000, flag1=20012749)
            """State 13"""
            SetEventFlag(20012744, FlagState.Off)
            """State 4"""
            Quit()
        elif GetEventFlag(20012740) and not GetEventFlag(20019401):
            """State 5,6"""
            if not GetEventFlag(20019400):
                """State 7,18"""
                # talk:114150000:"Tis just as the woman said it would be."
                # talk:114150001:"Lord of the Erdtree, Lord of Marika..."
                # talk:114150002:"You too deserve to face the reckoning."
                assert t414152001_x5(text3=114150000, flag3=20019400, flag4=20019402, flag5=20012745)
            else:
                """State 8,9"""
                if GetEventFlag(20019403):
                    """State 10,15"""
                    SetEventFlag(20019401, FlagState.On)
                else:
                    """State 11,16"""
                    SetEventFlag(20019401, FlagState.On)
            """State 12"""
            SetEventFlag(20012740, FlagState.Off)
    """Unused"""
    """State 20"""
    t414152001_x5(text3=114165000, flag3=20019401, flag4=20019402, flag5=20012745)
    Quit()
    """State 21"""
    t414152001_x5(text3=114160000, flag3=20019401, flag4=20019402, flag5=20012745)
    Quit()
    """State 22"""
    return 0

def t414152001_x5(text3=_, flag3=_, flag4=20019402, flag5=20012745):
    """State 0,2"""
    SetEventFlag(20019533, FlagState.On)
    """State 1"""
    SetEventFlag(flag3, FlagState.On)
    """State 6"""
    SetEventFlag(flag4, FlagState.On)
    """State 9"""
    assert t414152001_x1(text1=text3, mode1=1)
    """State 3"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 4"""
        pass
    elif GetSelfHP() < 0:
        """State 8,10"""
        assert t414152001_x2()
    """State 7"""
    SetEventFlag(flag5, FlagState.Off)
    """State 5"""
    SetEventFlag(20019533, FlagState.Off)
    """State 11"""
    return 0

def t414152001_x6(text2=114170000, flag2=20012748):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 7"""
    assert t414152001_x1(text1=text2, mode1=1)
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

def t414152001_x7():
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 1"""
        call = t414152001_x3()
        assert not GetEventFlag(7630)
        """State 2"""
        call = t414152001_x0()
        assert GetEventFlag(7630)
    """Unused"""
    """State 3"""
    return 0

def t414152001_x8(text1=114180000, flag1=20012749):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 6"""
    assert t414152001_x1(text1=text1, mode1=1)
    """State 4"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3,5"""
    SetEventFlag(flag1, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 7"""
    return 0

