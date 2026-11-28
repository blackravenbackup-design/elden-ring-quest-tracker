# -*- coding: utf-8 -*-
def t348201500_1():
    """State 0,1"""
    SetUpdateDistance(100)
    assert CheckSelfDeath()
    """State 3"""
    assert t348201500_x2()
    """State 2"""
    EndMachine(1103)
    Quit()

def t348201500_x0(text1=34880500, mode1=1):
    """State 0,4"""
    assert t348201500_x1() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:34880500:"Ahh, how could you..."
    # talk:34880501:"Is this your true heart?"
    # talk:34880502:"Was I... was it all...for this?"
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode1 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t348201500_x1():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t348201500_x2():
    """State 0,1"""
    # talk:34880500:"Ahh, how could you..."
    # talk:34880501:"Is this your true heart?"
    # talk:34880502:"Was I... was it all...for this?"
    assert t348201500_x0(text1=34880500, mode1=1)
    """State 2"""
    return 0

