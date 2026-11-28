# -*- coding: utf-8 -*-
def t425152001_1():
    """State 0,1"""
    t425152001_x5()
    Quit()

def t425152001_x0():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t425152001_x1(text1=125020000, mode1=1):
    """State 0,4"""
    assert t425152001_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:125020000:"Kind Miquella…"
    # talk:125020001:"In godhood shall you rise…"
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode1 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t425152001_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t425152001_x3():
    """State 0,1"""
    assert GetEventFlag(20012760)
    """State 2,5"""
    # talk:125020000:"Kind Miquella…"
    # talk:125020001:"In godhood shall you rise…"
    assert t425152001_x4(text1=125020000, flag1=20012761)
    """State 4"""
    SetEventFlag(20012760, FlagState.Off)
    """State 3"""
    Quit()
    """Unused"""
    """State 6"""
    return 0

def t425152001_x4(text1=125020000, flag1=20012761):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 6"""
    assert t425152001_x1(text1=text1, mode1=1)
    """State 4"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3,5"""
    SetEventFlag(flag1, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 7"""
    return 0

def t425152001_x5():
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 1"""
        call = t425152001_x3()
        assert not GetEventFlag(7630)
        """State 2"""
        call = t425152001_x0()
        assert GetEventFlag(7630)
    """Unused"""
    """State 3"""
    return 0

