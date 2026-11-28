# -*- coding: utf-8 -*-
def t301011205_1():
    """State 0"""
    while True:
        """State 5"""
        SetUpdateDistance(100)
        """State 1"""
        if GetDistanceToPlayer() < 10 and not IsPlayerDead() and not CheckSelfDeath():
            """State 2,6"""
            call = t301011205_x4()
            assert IsPlayerDead() or CheckSelfDeath()
        elif IsPlayerDead():
            """State 3,7"""
            call = t301011205_x3()
            assert not IsPlayerDead()
        elif CheckSelfDeath():
            """State 4,8"""
            call = t301011205_x5()
            assert not CheckSelfDeath()

def t301011205_1001():
    """State 0,2,3"""
    assert t301011205_x3()
    """State 1"""
    EndMachine(1001)
    Quit()

def t301011205_1102():
    """State 0,2,3"""
    t301011205_x4()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t301011205_1103():
    """State 0,2,3"""
    assert t301011205_x5()
    """State 1"""
    EndMachine(1103)
    Quit()

def t301011205_2000():
    """State 0,2,3"""
    # actionbutton:6000:"Talk"
    assert t301011205_x0(actionbutton1=6000, flag1=6001, flag2=6000, flag3=6000, flag4=6000, flag5=6000, flag6=6001)
    """State 1"""
    EndMachine(2000)
    Quit()

def t301011205_x0(actionbutton1=6000, flag1=6001, flag2=6000, flag3=6000, flag4=6000, flag5=6000, flag6=6001):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert GetEventFlag(flag1) or GetEventFlag(flag2) or GetEventFlag(flag3) or GetEventFlag(flag4) or GetEventFlag(flag5)
        """State 4"""
        assert not GetEventFlag(flag6)
        """State 2"""
        if (GetEventFlag(flag6) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag1) and not GetEventFlag(flag2) and not GetEventFlag(flag3)
            and not GetEventFlag(flag4) and not GetEventFlag(flag5))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t301011205_x1(text1=_, mode1=1):
    """State 0,4"""
    assert t301011205_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t301011205_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t301011205_x3():
    """State 0,1"""
    # talk:30108300:"I made a grave error."
    assert t301011205_x1(text1=30108300, mode1=1)
    """State 2"""
    return 0

def t301011205_x4():
    """State 0,2"""
    if GetEventFlag(12059155):
        """State 3"""
        pass
    else:
        """State 4,5"""
        SetEventFlag(12059155, FlagState.On)
        """State 6"""
        # talk:30108100:"You seek violence, heedless of my warning, though you have been raised to a knight of the dynasty?"
        # talk:30108101:"I am pained, to the very depths of my being."
        # talk:30108102:"I'll ensure you regret this, my lambkin."
        # talk:30108103:"Enjoy your miserable death."
        assert t301011205_x1(text1=30108100, mode1=1)
    """State 1"""
    Quit()
    """Unused"""
    """State 7"""
    return 0

def t301011205_x5():
    """State 0,1"""
    # talk:30108400:"Why must I be..."
    # talk:30108401:"Disgraced by this lowborn..."
    assert t301011205_x1(text1=30108400, mode1=1)
    """State 2"""
    return 0

