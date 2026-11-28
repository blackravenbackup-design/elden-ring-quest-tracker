# -*- coding: utf-8 -*-
def t326101600_1():
    """State 0,1"""
    t326101600_x2()
    Quit()

def t326101600_x0():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6350:"Examine"
        assert t326101600_x4(actionbutton1=6350, flag1=6001, flag2=6000, flag3=6000, flag4=6000, flag5=6000, flag6=6000)
        """State 3"""
        assert t326101600_x3() or GetDistanceToPlayer() > 3
        """State 1"""
        assert t326101600_x5()
    """Unused"""
    """State 4"""
    return 0

def t326101600_x1():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t326101600_x2():
    """State 0"""
    if not IsClientPlayer():
        """State 1"""
        Label('L0')
        call = t326101600_x0()
        assert IsClientPlayer()
    else:
        pass
    """State 2"""
    call = t326101600_x1()
    assert not IsClientPlayer()
    Goto('L0')
    """Unused"""
    """State 3"""
    return 0

def t326101600_x3():
    """State 0,7"""
    ClearPreviousMenuSelection()
    while True:
        """State 1"""
        ClearTalkListData()
        """State 2"""
        # action:23260000:"Learn skills"
        AddTalkListData(1, 23260000, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 3"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 5,8"""
            OpenRegularShop(100075, 100099)
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        else:
            """State 6,9"""
            return 0

def t326101600_x4(actionbutton1=6350, flag1=6001, flag2=6000, flag3=6000, flag4=6000, flag5=6000, flag6=6000):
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
        # actionbutton:6350:"Examine"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t326101600_x5():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

