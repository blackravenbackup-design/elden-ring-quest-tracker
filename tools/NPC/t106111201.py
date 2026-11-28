# -*- coding: utf-8 -*-
def t106111201_1():
    """State 0,1"""
    t106111201_x3()
    Quit()

def t106111201_x0():
    """State 0,1"""
    if not CheckSpecificPersonTalkHasEnded(0):
        """State 7"""
        ClearTalkProgressData()
        StopEventAnimWithoutForcingConversationEnd(0)
        """State 6"""
        ReportConversationEndToHavokBehavior()
    else:
        pass
    """State 2"""
    if CheckSpecificPersonGenericDialogIsOpen(0):
        """State 3"""
        ForceCloseGenericDialog()
    else:
        pass
    """State 4"""
    if CheckSpecificPersonMenuIsOpen(-1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0):
        """State 5"""
        ForceCloseMenu()
    else:
        pass
    """State 8"""
    return 0

def t106111201_x1(text1=_, flag1=_, mode1=1):
    """State 0,5"""
    assert t106111201_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode1 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t106111201_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t106111201_x3():
    """State 0"""
    while True:
        """State 2"""
        call = t106111201_x4()
        assert IsClientPlayer()
        """State 1"""
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t106111201_x4():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(12019270) and not GetEventFlag(12019271):
            """State 2,10"""
            # talk:10622000:"O Shadow, thou'rt the last."
            # talk:10622001:"Tell the Two Fingers,"
            # talk:10622002:"That Ranni the Witch cometh, to rend thy flesh."
            # talk:10622003:"With a fateful wound, ne'er to heal."
            call = t106111201_x1(text1=10622000, flag1=12019271, mode1=1)
            if call.Done():
                pass
            elif GetDistanceToPlayer() > 95:
                """State 9"""
                assert t106111201_x0()
        elif GetEventFlag(12019272) and not GetEventFlag(12019273):
            """State 3"""
            if GetEventFlag(1045379208):
                """State 4,11"""
                # talk:10623000:"Beautifully fought."
                # talk:10623001:"My thanks. 'Twas more of a challenge than I envisioned."
                # talk:10623002:"Now I can finally stand before them."
                # talk:10623003:"This is farewell, my dear."
                # talk:10623004:"Tell Blaidd, and Iji..."
                # talk:10623005:"I love them."
                call = t106111201_x1(text1=10623000, flag1=12019273, mode1=1)
                if call.Done():
                    pass
                elif GetDistanceToPlayer() > 90:
                    """State 12"""
                    assert t106111201_x0()
            else:
                """State 5,13"""
                # talk:10623050:"Beautifully fought."
                # talk:10623051:"My thanks. 'Twas more of a challenge than I envisioned."
                # talk:10623052:"Now I can finally stand before them."
                # talk:10623053:"This is farewell, my dear."
                call = t106111201_x1(text1=10623050, flag1=12019273, mode1=1)
                if call.Done():
                    pass
                elif GetDistanceToPlayer() > 90:
                    """State 14"""
                    assert t106111201_x0()
            """State 6"""
            assert CheckSpecificPersonTalkHasEnded(0)
            """State 7"""
            SetEventFlag(12012716, FlagState.Off)
            """State 8"""
            Quit()
    """Unused"""
    """State 15"""
    return 0

