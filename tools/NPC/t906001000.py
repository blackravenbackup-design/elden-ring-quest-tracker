# -*- coding: utf-8 -*-
def t906001000_1():
    """State 0,1"""
    t906001000_x11(text1=990115010, text2=990115020, text3=990115030, text4=990115050, text5=990115040, text6=990115060,
                   text7=990115070, text8=990115080, text9=990004090, text10=990004100, text11=990115900, text12=990115000,
                   flag1=10000545, flag2=10000546, flag3=10000910, flag4=10000901, flag5=10000902, flag6=10000903,
                   z1=10000, flag7=10000548, val1=10)
    Quit()

def t906001000_x0():
    """State 0,2"""
    assert t906001000_x13()
    """State 1,3"""
    return 0

def t906001000_x1(text1=990115010, text2=990115020, text3=990115030, text4=990115050, text5=990115040, text6=990115060,
                  text7=990115070, text8=990115080, text9=990004090, text10=990004100, text11=990115900, text12=990115000,
                  flag1=10000545, flag2=10000546, flag3=10000910, flag4=10000901, flag5=10000902, flag6=10000903,
                  z1=10000, flag7=10000548, val1=10):
    """State 0"""
    while True:
        """State 6"""
        # actionbutton:6400:"Talk"
        call = t906001000_x12(actionbutton1=6400, flag3=flag3, flag1=flag1, flag7=flag7, flag2=flag2)
        if call.Done():
            """State 1"""
            call = t906001000_x3(text1=text1, text2=text2, text3=text3, text4=text4, text5=text5, text6=text6,
                                 text7=text7, text8=text8, z1=z1, flag1=flag1, flag2=flag2, flag7=flag7)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                """State 2"""
                Label('L0')
                call = t906001000_x4(text9=text9, text10=text10, text11=text11, flag3=flag3, flag4=flag4, flag5=flag5,
                                     flag6=flag6, val1=val1)
                def ExitPause():
                    RemoveMyAggro()
                if call.Done():
                    continue
                elif IsPlayerDead():
                    pass
            elif IsPlayerDead():
                pass
            elif GetDistanceToPlayer() > GetWorkValue(3):
                """State 4"""
                Label('L1')
                call = t906001000_x15()
                if call.Done():
                    continue
                elif IsAttackedBySomeone():
                    Goto('L0')
        elif IsPlayerDead():
            pass
        elif (GetDistanceToPlayer() < val1 and not GetWorkValue(0) > 1 and not GetEventFlag(flag3) and not GetEventFlag(flag1)
              and not GetEventFlag(flag2)):
            """State 5"""
            call = t906001000_x6(text12=text12)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                Goto('L0')
            elif IsPlayerDead():
                pass
            elif GetDistanceToPlayer() > GetWorkValue(3):
                Goto('L1')
        elif IsAttackedBySomeone():
            Goto('L0')
        """State 3"""
        assert t906001000_x5()
    """Unused"""
    """State 7"""
    return 0

def t906001000_x2():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t906001000_x3(text1=990115010, text2=990115020, text3=990115030, text4=990115050, text5=990115040, text6=990115060,
                  text7=990115070, text8=990115080, z1=10000, flag1=10000545, flag2=10000546, flag7=10000548):
    """State 0,1"""
    if not GetEventFlag(flag1) and not GetEventFlag(flag2):
        """State 2"""
        if not GetWorkValue(1) > 1:
            """State 3"""
            SetWorkValue(1, 1)
            """State 22"""
            assert t906001000_x7(text12=text1, flag9=0, mode2=1)
        else:
            """State 4,23"""
            assert t906001000_x7(text12=text2, flag9=0, mode2=1)
        """State 5"""
        ClearTalkListData()
        """State 6"""
        AddTalkListData(1, 14040000, -1)
        AddTalkListData(2, 14040001, -1)
        """State 7"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 8"""
        if GetTalkListEntryResult() == 1:
            """State 9,29"""
            assert t906001000_x7(text12=text3, flag9=0, mode2=1)
            """State 16"""
            ClearTalkListData()
            """State 17"""
            AddTalkListData(1, 14040000, -1)
            AddTalkListData(2, 14040001, -1)
            """State 18"""
            OpenConversationChoicesMenu(0)
            assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 19"""
            if GetTalkListEntryResult() == 1:
                """State 20,11"""
                SetEventFlag(flag7, FlagState.On)
                """State 24"""
                assert t906001000_x7(text12=text4, flag9=0, mode2=1)
                Goto('L0')
            else:
                """State 21"""
                pass
        else:
            """State 10"""
            pass
        """State 25"""
        assert t906001000_x7(text12=text5, flag9=0, mode2=1)
    elif GetEventFlag(flag1):
        """State 12,26"""
        assert t906001000_x7(text12=text6, flag9=0, mode2=1)
    else:
        """State 13"""
        if not GetWorkValue(2) > 1:
            """State 14"""
            SetWorkValue(2, 1)
            """State 27"""
            assert t906001000_x7(text12=text7, flag9=0, mode2=1)
        else:
            """State 15,28"""
            assert t906001000_x7(text12=text8, flag9=0, mode2=1)
    """State 30"""
    Label('L0')
    return 0

def t906001000_x4(text9=990004090, text10=990004100, text11=990115900, flag3=10000910, flag4=10000901, flag5=10000902,
                  flag6=10000903, val1=10):
    """State 0,12"""
    assert t906001000_x13() and GetCurrentStateElapsedFrames() > 2
    """State 1,2"""
    if not GetEventFlag(flag3):
        """State 3"""
        if GetDistanceToPlayer() < val1:
            """State 8"""
            if not GetEventFlag(flag4):
                """State 6"""
                pass
            else:
                """State 7"""
                pass
        else:
            """State 4"""
            pass
    else:
        """State 5"""
        Label('L0')
        assert GetDistanceToPlayer() < val1
        """State 9"""
        if not GetEventFlag(flag6):
            """State 11,16"""
            call = t906001000_x9(text9=text11, flag8=1, mode1=1, flag4=flag6)
            if call.Done():
                pass
            elif GetDistanceToPlayer() > GetWorkValue(3):
                """State 13"""
                assert t906001000_x13()
        else:
            """State 10"""
            pass
    """State 17"""
    Label('L1')
    return 0
    """Unused"""
    """State 14"""
    call = t906001000_x8(text9=text9, flag4=flag4)
    if call.Done():
        Goto('L1')
    elif GetEventFlag(flag3):
        Goto('L0')
    """State 15"""
    call = t906001000_x8(text9=text10, flag4=flag5)
    if call.Done():
        Goto('L1')
    elif GetEventFlag(flag3):
        Goto('L0')

def t906001000_x5():
    """State 0,1,2"""
    return 0

def t906001000_x6(text12=990115000):
    """State 0,1"""
    SetWorkValue(0, 1)
    """State 2"""
    assert t906001000_x7(text12=text12, flag9=1, mode2=1)
    """State 3"""
    return 0

def t906001000_x7(text12=_, flag9=_, mode2=1):
    """State 0,4"""
    assert t906001000_x14() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text12, -1, -1, flag9)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode2 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t906001000_x8(text9=_, flag4=_):
    """State 0,1"""
    call = t906001000_x9(text9=text9, flag8=0, mode1=1, flag4=flag4)
    if call.Done():
        pass
    elif GetDistanceToPlayer() > GetWorkValue(3):
        """State 2"""
        assert t906001000_x13()
    """State 3"""
    return 0

def t906001000_x9(text9=_, flag8=_, mode1=1, flag4=_):
    """State 0,5"""
    assert t906001000_x14() and CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    SetEventFlag(flag4, FlagState.On)
    """State 1"""
    TalkToPlayer(text9, -1, -1, flag8)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode1 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t906001000_x10(text1=990115010, text2=990115020, text3=990115030, text4=990115050, text5=990115040, text6=990115060,
                   text7=990115070, text8=990115080, text9=990004090, text10=990004100, text11=990115900, text12=990115000,
                   flag1=10000545, flag2=10000546, flag3=10000910, flag4=10000901, flag5=10000902, flag6=10000903,
                   z1=10000, flag7=10000548, val1=10):
    """State 0"""
    while True:
        """State 1"""
        call = t906001000_x1(text1=text1, text2=text2, text3=text3, text4=text4, text5=text5, text6=text6, text7=text7,
                             text8=text8, text9=text9, text10=text10, text11=text11, text12=text12, flag1=flag1,
                             flag2=flag2, flag3=flag3, flag4=flag4, flag5=flag5, flag6=flag6, z1=z1, flag7=flag7,
                             val1=val1)
        assert IsClientPlayer()
        """State 2"""
        call = t906001000_x2()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t906001000_x11(text1=990115010, text2=990115020, text3=990115030, text4=990115050, text5=990115040, text6=990115060,
                   text7=990115070, text8=990115080, text9=990004090, text10=990004100, text11=990115900, text12=990115000,
                   flag1=10000545, flag2=10000546, flag3=10000910, flag4=10000901, flag5=10000902, flag6=10000903,
                   z1=10000, flag7=10000548, val1=10):
    """State 0,1"""
    SetWorkValue(0, 0)
    SetWorkValue(1, 0)
    SetWorkValue(2, 0)
    SetWorkValue(3, val1 + 2)
    """State 2"""
    call = t906001000_x10(text1=text1, text2=text2, text3=text3, text4=text4, text5=text5, text6=text6, text7=text7,
                          text8=text8, text9=text9, text10=text10, text11=text11, text12=text12, flag1=flag1, flag2=flag2,
                          flag3=flag3, flag4=flag4, flag5=flag5, flag6=flag6, z1=z1, flag7=flag7, val1=val1)
    assert CheckSelfDeath()
    """State 3"""
    t906001000_x0()
    Quit()
    """Unused"""
    """State 4"""
    return 0

def t906001000_x12(actionbutton1=6400, flag3=10000910, flag1=10000545, flag7=10000548, flag2=10000546):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert not GetEventFlag(flag3)
        """State 2"""
        if not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()):
            pass
        # actionbutton:6400:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
        elif GetEventFlag(flag3):
            pass
    """State 4"""
    return 0

def t906001000_x13():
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

def t906001000_x14():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t906001000_x15():
    """State 0,1"""
    assert t906001000_x13()
    """State 2"""
    return 0

