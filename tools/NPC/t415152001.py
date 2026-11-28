# -*- coding: utf-8 -*-
def t415152001_1():
    """State 0,1"""
    t415152001_x7()
    Quit()

def t415152001_x0():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t415152001_x1(text1=_, mode1=1):
    """State 0,4"""
    assert t415152001_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t415152001_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t415152001_x3():
    """State 0,2"""
    assert t415152001_x4()
    """State 1"""
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t415152001_x4():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(20012750) and not GetEventFlag(20012757):
            """State 2,4"""
            if not GetEventFlag(20012756):
                """State 5,13"""
                # talk:115145000:"You and I, fighting."
                # talk:115145001:"A tragedy, this is."
                assert t415152001_x5(text3=115145000, flag3=20012756, flag4=20012758, flag5=20012753)
            else:
                """State 6,12"""
                # talk:115146000:"Miquella the Kind..."
                # talk:115146001:"will help us forget."
                assert t415152001_x5(text3=115146000, flag3=20012757, flag4=20012758, flag5=20012753)
            """State 3"""
            SetEventFlag(20012750, FlagState.Off)
        elif GetEventFlag(20012751) and GetSelfHP() > 0.01:
            """State 7,14"""
            # talk:115147000:"One day, you will forget."
            # talk:115147001:"The guidance..."
            assert t415152001_x6(text2=115147000, flag2=20012754)
            """State 11"""
            SetEventFlag(20012751, FlagState.Off)
        elif GetEventFlag(20012752):
            """State 8,15"""
            # talk:115148000:"Sad, forever?"
            assert t415152001_x8(text1=115148000, flag1=20012755)
            """State 10"""
            SetEventFlag(20012752, FlagState.Off)
            """State 9"""
            Quit()
    """Unused"""
    """State 16"""
    return 0

def t415152001_x5(text3=_, flag3=_, flag4=20012758, flag5=20012753):
    """State 0,2"""
    SetEventFlag(20019533, FlagState.On)
    """State 1"""
    SetEventFlag(flag3, FlagState.On)
    """State 6"""
    SetEventFlag(flag4, FlagState.On)
    """State 9"""
    assert t415152001_x1(text1=text3, mode1=1)
    """State 3"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 4"""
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

def t415152001_x6(text2=115147000, flag2=20012754):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 7"""
    assert t415152001_x1(text1=text2, mode1=1)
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

def t415152001_x7():
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 1"""
        call = t415152001_x3()
        assert not GetEventFlag(7630)
        """State 2"""
        call = t415152001_x0()
        assert GetEventFlag(7630)
    """Unused"""
    """State 3"""
    return 0

def t415152001_x8(text1=115148000, flag1=20012755):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 6"""
    assert t415152001_x1(text1=text1, mode1=1)
    """State 4"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3,5"""
    SetEventFlag(flag1, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 7"""
    return 0

