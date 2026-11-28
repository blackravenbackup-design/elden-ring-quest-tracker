# -*- coding: utf-8 -*-
def t416152001_1():
    """State 0,1"""
    t416152001_x7()
    Quit()

def t416152001_x0():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t416152001_x1(text1=_, mode1=1):
    """State 0,4"""
    assert t416152001_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t416152001_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t416152001_x3():
    """State 0,2"""
    assert t416152001_x4()
    """State 1"""
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t416152001_x4():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(20019235) and not GetEventFlag(20019246):
            """State 2,8"""
            if not GetEventFlag(20019245):
                """State 9,21"""
                # talk:116340000:"Righteous Tarnished. It appears that our interests have aligned."
                # talk:116340001:"A balm upon my soul it is, that we do not meet today as enemies."
                # talk:116340002:"Now, my blade. Watch closely."
                assert t416152001_x6(text2=116340000, flag2=20019245, flag3=20019249, flag4=20019240)
            else:
                """State 10,20"""
                # talk:116350000:"Ha-hah!"
                # talk:116350001:"How readily the sensation returns! The runaway spirit of war!"
                assert t416152001_x6(text2=116350000, flag2=20019246, flag3=20019249, flag4=20019240)
            """State 3"""
            SetEventFlag(20019235, FlagState.Off)
        elif GetEventFlag(20019236) and not GetEventFlag(20019247):
            """State 4,18"""
            # talk:116360000:"Lady Leda. Your suspicions were dead-on."
            # talk:116360001:"In the end, I could not bury the memories."
            # talk:116360002:"Of Lord Mohg, and our pact of blood."
            assert t416152001_x6(text2=116360000, flag2=20019247, flag3=20019249, flag4=20019240)
            """State 6"""
            SetEventFlag(20019236, FlagState.Off)
        elif GetEventFlag(20019237) and not GetEventFlag(20019248):
            """State 5,19"""
            # talk:116370000:"Well, good Freyja."
            # talk:116370001:"It will be my honour to test my blade against a Redmane."
            assert t416152001_x6(text2=116370000, flag2=20019248, flag3=20019249, flag4=20019240)
            """State 7"""
            SetEventFlag(20019237, FlagState.Off)
        elif GetEventFlag(20019238):
            """State 11,15"""
            SetEventFlag(20019537, FlagState.On)
            """State 22"""
            # talk:116330000:"I am Ansbach of the Pureblood Knights."
            # talk:116330001:"I stand with blade aloft, blood afire."
            # talk:116330002:"For the dignity of my lord and master, Mohg."
            assert t416152001_x5(text3=116330000, flag5=20019243)
            """State 14"""
            SetEventFlag(20019238, FlagState.Off)
            """State 16"""
            SetEventFlag(20019537, FlagState.Off)
        elif GetEventFlag(20019239):
            """State 12,23"""
            # talk:116380000:"Lord Mohg, your honour..."
            # talk:116380001:"Was my only..."
            assert t416152001_x8(text1=116380000, flag1=20019244)
            """State 17"""
            SetEventFlag(20019239, FlagState.Off)
            """State 13"""
            Quit()
    """Unused"""
    """State 24"""
    return 0

def t416152001_x5(text3=116330000, flag5=20019243):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 7"""
    assert t416152001_x1(text1=text3, mode1=1)
    """State 4"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 3"""
        pass
    elif GetSelfHP() < 0:
        """State 6"""
        pass
    """State 5"""
    SetEventFlag(flag5, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 8"""
    return 0

def t416152001_x6(text2=_, flag2=_, flag3=20019249, flag4=20019240):
    """State 0,2"""
    SetEventFlag(20019533, FlagState.On)
    """State 1"""
    SetEventFlag(flag2, FlagState.On)
    """State 6"""
    SetEventFlag(flag3, FlagState.On)
    """State 9"""
    assert t416152001_x1(text1=text2, mode1=1)
    """State 3"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 4"""
        pass
    elif GetSelfHP() < 0:
        """State 8"""
        pass
    """State 7"""
    SetEventFlag(flag4, FlagState.Off)
    """State 5"""
    SetEventFlag(20019533, FlagState.Off)
    """State 10"""
    return 0

def t416152001_x7():
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 1"""
        call = t416152001_x3()
        assert not GetEventFlag(7630)
        """State 2"""
        call = t416152001_x0()
        assert GetEventFlag(7630)
    """Unused"""
    """State 3"""
    return 0

def t416152001_x8(text1=116380000, flag1=20019244):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 6"""
    assert t416152001_x1(text1=text1, mode1=1)
    """State 4"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3,5"""
    SetEventFlag(flag1, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 7"""
    return 0

