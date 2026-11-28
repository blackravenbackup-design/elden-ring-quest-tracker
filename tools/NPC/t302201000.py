# -*- coding: utf-8 -*-
def t302201000_0():
    """State 0"""
    while True:
        """State 1"""
        call = t302201000_x3()
        assert IsClientPlayer()
        """State 2"""
        call = t302201000_x4()
        assert not IsClientPlayer()

def t302201000_x0(text1=30202800, flag1=10009376, mode1=1):
    """State 0,5"""
    assert t302201000_x1() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 1"""
    # talk:30202800:" "
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode1 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t302201000_x1():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t302201000_x2():
    """State 0"""
    if not GetEventFlag(10009376):
        """State 1"""
        assert GetEventFlag(10009374)
        """State 3"""
        assert GetCurrentStateElapsedTime() > 1
        """State 4"""
        # talk:30202800:" "
        assert t302201000_x0(text1=30202800, flag1=10009376, mode1=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t302201000_x3():
    """State 0"""
    while True:
        """State 1"""
        call = t302201000_x5()
        assert not GetEventFlag(3260)
        """State 2"""
        call = t302201000_x6()
        assert GetEventFlag(3260)
    """Unused"""
    """State 3"""
    return 0

def t302201000_x4():
    """State 0,1"""
    return 0

def t302201000_x5():
    """State 0,1"""
    assert t302201000_x2()
    """State 2"""
    return 0

def t302201000_x6():
    """State 0,1"""
    return 0

