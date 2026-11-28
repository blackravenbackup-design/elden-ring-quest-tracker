# -*- coding: utf-8 -*-
def t418152001_1():
    """State 0,1"""
    t418152001_x8()
    Quit()

def t418152001_x0():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t418152001_x1(text1=_, mode1=1):
    """State 0,4"""
    assert t418152001_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t418152001_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t418152001_x3():
    """State 0,3"""
    assert t418152001_x4()
    """State 2"""
    assert t418152001_x5()
    """State 1"""
    Quit()
    """Unused"""
    """State 4"""
    return 0

def t418152001_x4():
    """State 0,1"""
    if GetEventFlag(20012711):
        """State 7,16"""
        # talk:118130000:"Don't you dare approach Miquella the Kind."
        # talk:118130001:"Needle Knight Leda, Dryleaf Dane, and our allies..."
        # talk:118130002:"Will never allow this."
        assert t418152001_x1(text1=118130000, mode1=1)
    elif GetEventFlag(20012712):
        """State 2,11"""
        # talk:118130100:"Don't you dare approach Miquella the Kind."
        # talk:118130101:"Needle Knight Leda, Dryleaf Dane, and our allies..."
        # talk:118130102:"Will never allow this."
        assert t418152001_x1(text1=118130100, mode1=1)
    elif GetEventFlag(20012713):
        """State 3,12"""
        # talk:118130200:"Don't you dare approach Miquella the Kind."
        # talk:118130201:"Needle Knight Leda, Dryleaf Dane, and our ally..."
        # talk:118130202:"Will never allow this."
        assert t418152001_x1(text1=118130200, mode1=1)
    elif GetEventFlag(20012714):
        """State 4,13"""
        # talk:118130300:"Don't you dare approach Miquella the Kind."
        # talk:118130301:"Needle Knight Leda, Dryleaf Dane, and our ally..."
        # talk:118130302:"Will never allow this."
        assert t418152001_x1(text1=118130300, mode1=1)
    elif GetEventFlag(20012715):
        """State 5,14"""
        # talk:118131000:"Don't you dare approach Miquella the Kind."
        # talk:118131001:"Needle Knight Leda and Dryleaf Dane..."
        # talk:118131002:"Will never allow this."
        assert t418152001_x1(text1=118131000, mode1=1)
    elif GetEventFlag(20012716):
        """State 6,15"""
        # talk:118131100:"Don't you dare approach Miquella the Kind."
        # talk:118131101:"Needle Knight Leda and Dryleaf Dane..."
        # talk:118131102:"Will never allow this."
        assert t418152001_x1(text1=118131100, mode1=1)
    """State 8"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 9,10"""
    SetEventFlag(20019294, FlagState.On)
    """State 17"""
    return 0

def t418152001_x5():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(20012717) and not GetEventFlag(20019291):
            """State 2,15"""
            if not GetEventFlag(7648) and not GetEventFlag(7649):
                """State 16,17"""
                SetEventFlag(20019290, FlagState.On)
                """State 18"""
                SetEventFlag(20019291, FlagState.On)
            else:
                """State 19,8"""
                if not GetEventFlag(20019290):
                    """State 9,20"""
                    if not GetEventFlag(7648):
                        """State 21,29"""
                        # talk:118132100:"I am sorry."
                        # talk:118132101:"When we stood before the withered arm."
                        assert t418152001_x6(text3=118132100, flag3=20019290, flag4=20019295, flag5=20019284)
                    else:
                        """State 22,31"""
                        # talk:118132000:"I am sorry."
                        # talk:118132001:"For speaking to you as a compatriot."
                        # talk:118132002:"When we stood before the withered arm."
                        assert t418152001_x6(text3=118132000, flag3=20019290, flag4=20019295, flag5=20019284)
                else:
                    """State 10,28"""
                    # talk:118133000:"By way of apology, I will reveal the marrow of my sword."
                    # talk:118133001:"Its needles, that will stitch you into death."
                    assert t418152001_x6(text3=118133000, flag3=20019291, flag4=20019295, flag5=20019284)
            """State 3"""
            SetEventFlag(20012717, FlagState.Off)
            continue
        elif GetEventFlag(20012718) and not GetEventFlag(20019292):
            """State 4,26"""
            # talk:118134000:"I can't fathom your convictions."
            # talk:118134001:"After knowing Kindly Miquella, what remains to pledge to your Lord of Blood?"
            assert t418152001_x6(text3=118134000, flag3=20019292, flag4=20019295, flag5=20019285)
            """State 6"""
            SetEventFlag(20012718, FlagState.Off)
            continue
        elif GetEventFlag(20019280) and not GetEventFlag(20019293):
            """State 5,27"""
            # talk:118135000:"Thiollier."
            # talk:118135001:"I seem to have made a poor judgement."
            # talk:118135002:"About you. Or perhaps, St. Trina."
            assert t418152001_x6(text3=118135000, flag3=20019293, flag4=20019295, flag5=20019286)
            """State 7"""
            SetEventFlag(20019280, FlagState.Off)
            continue
        elif GetEventFlag(20019281) and GetSelfHP() > 0.01:
            """State 11,30"""
            # talk:118136000:"With this battle I send you on. It was an honour to face a worthy lord."
            # talk:118136001:"Now, go."
            assert t418152001_x7(text2=118136000, flag2=20019287)
            """State 25"""
            SetEventFlag(20019281, FlagState.Off)
            continue
        elif GetEventFlag(20019282):
            """State 12,32"""
            # talk:118137000:"Kindly Miquella..."
            # talk:118137001:"Make the world... A gentler place..."
            assert t418152001_x9(text1=118137000, flag1=20019288)
            """State 23"""
            SetEventFlag(20019282, FlagState.Off)
        elif GetEventFlag(20019283):
            """State 13,33"""
            # talk:118137000:"Kindly Miquella..."
            # talk:118137001:"Make the world... A gentler place..."
            assert t418152001_x9(text1=118137000, flag1=20019289)
            """State 24"""
            SetEventFlag(20019283, FlagState.Off)
        """State 14"""
        Quit()
    """Unused"""
    """State 34"""
    return 0

def t418152001_x6(text3=_, flag3=_, flag4=20019295, flag5=_):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 2"""
    SetEventFlag(flag3, FlagState.On)
    """State 6"""
    SetEventFlag(flag4, FlagState.On)
    """State 9"""
    assert t418152001_x1(text1=text3, mode1=1)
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

def t418152001_x7(text2=118136000, flag2=20019287):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 7"""
    assert t418152001_x1(text1=text2, mode1=1)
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

def t418152001_x8():
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 1"""
        call = t418152001_x3()
        assert not GetEventFlag(7630)
        """State 2"""
        call = t418152001_x0()
        assert GetEventFlag(7630)
    """Unused"""
    """State 3"""
    return 0

def t418152001_x9(text1=118137000, flag1=_):
    """State 0,1"""
    SetEventFlag(20019533, FlagState.On)
    """State 6"""
    assert t418152001_x1(text1=text1, mode1=1)
    """State 4"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3,5"""
    SetEventFlag(flag1, FlagState.Off)
    """State 2"""
    SetEventFlag(20019533, FlagState.Off)
    """State 7"""
    return 0

