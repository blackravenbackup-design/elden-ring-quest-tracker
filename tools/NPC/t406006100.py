# -*- coding: utf-8 -*-
def t406006100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t406006100_x6(flag5=4303, flag6=4301, flag7=4302, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag8=6000, flag9=6001, flag10=6000, flag11=6000, flag12=6000, z2=1, z3=1000000, z4=1000000,
                  z5=1000000, mode1=1, mode2=1)
    Quit()

def t406006100_1000():
    """State 0,2,3"""
    assert t406006100_x44()
    """State 1"""
    EndMachine(1000)
    Quit()

def t406006100_2000():
    """State 0,2,3"""
    assert t406006100_x40()
    """State 1"""
    EndMachine(2000)
    Quit()

def t406006100_x0(actionbutton1=6000, flag9=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000, flag8=_):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag9) or GetEventFlag(flag15) or GetEventFlag(flag16) or GetEventFlag(flag17) or
                GetEventFlag(flag18))
        """State 4"""
        assert not GetEventFlag(flag8)
        """State 2"""
        if (GetEventFlag(flag8) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag9) and not GetEventFlag(flag15) and not GetEventFlag(flag16)
            and not GetEventFlag(flag17) and not GetEventFlag(flag18))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t406006100_x1():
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

def t406006100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t406006100_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t406006100_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t406006100_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t406006100_x1()
    else:
        """State 4,7"""
        call = t406006100_x35()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t406006100_x1()
    """State 9"""
    return 0

def t406006100_x5():
    """State 0,1"""
    assert t406006100_x1()
    """State 2"""
    return 0

def t406006100_x6(flag5=4303, flag6=4301, flag7=4302, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag8=6000, flag9=6001, flag10=6000, flag11=6000, flag12=6000, z2=1, z3=1000000, z4=1000000,
                  z5=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t406006100_x23(flag5=flag5, flag6=flag6, flag7=flag7, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag8=flag8, flag9=flag9, flag10=flag10,
                              flag11=flag11, flag12=flag12, z2=z2, z3=z3, z4=z4, z5=z5, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t406006100_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t406006100_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag8=6000, flag9=6001, flag10=6000,
                  flag11=6000, flag12=6000, z2=1, z3=1000000, z4=1000000, z5=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t406006100_x10(actionbutton1=actionbutton1, flag8=flag8, flag9=flag9, z3=z3, z4=z4, z5=z5)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t406006100_x14(val1=val1, z2=z2)
            def WhilePaused():
                ChangeCameraIf(GetDistanceToPlayer() > 2.5, -1)
                RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
                GiveSpEffectToPlayer(9640)
                SetLookAtEntityForTalkIf(mode1 == 1, -1, 0)
                SetLookAtEntityForTalkIf(mode2 == 1, 0, -1)
            def ExitPause():
                ChangeCamera(-1)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif IsAttackedBySomeone() and not DoesSelfHaveSpEffect(9626) and not DoesSelfHaveSpEffect(9627):
            pass
        elif GetEventFlag(flag12):
            Goto('L0')
        elif GetEventFlag(flag10) and not GetEventFlag(flag11) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t406006100_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t406006100_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t406006100_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t406006100_x8(val2=10, val3=12):
    """State 0,1"""
    call = t406006100_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t406006100_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t406006100_x9(flag5=4303, val2=10, val3=12):
    """State 0,8"""
    assert t406006100_x37()
    """State 1"""
    if GetEventFlag(flag5):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t406006100_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t406006100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t406006100_x10(actionbutton1=6000, flag8=6000, flag9=6001, z3=1000000, z4=1000000, z5=1000000):
    """State 0,1"""
    call = t406006100_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t406006100_x0(actionbutton1=actionbutton1, flag9=flag9, flag15=6000, flag16=6000, flag17=6000,
                flag18=6000, flag8=flag8))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t406006100_x11(machine1=_, val6=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val6
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t406006100_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t406006100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t406006100_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t406006100_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t406006100_x13():
    """State 0,1"""
    assert t406006100_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t406006100_x14(val1=5, z2=1):
    """State 0,2"""
    assert t406006100_x24()
    """State 1"""
    call = t406006100_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t406006100_x26()
    """State 4"""
    return 0

def t406006100_x15():
    """State 0,1"""
    assert t406006100_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t406006100_x16(val5=12):
    """State 0,1"""
    call = t406006100_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t406006100_x27()
    """State 3"""
    return 0

def t406006100_x17():
    """State 0,1"""
    assert t406006100_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t406006100_x18(val2=10, val3=12):
    """State 0,5"""
    assert t406006100_x37()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t406006100_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t406006100_x29()
    """Unused"""
    """State 6"""
    return 0

def t406006100_x19():
    """State 0,2"""
    call = t406006100_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t406006100_x20():
    """State 0,1"""
    assert t406006100_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t406006100_x21():
    """State 0,1"""
    assert t406006100_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t406006100_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t406006100_x23(flag5=4303, flag6=4301, flag7=4302, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag8=6000, flag9=6001, flag10=6000, flag11=6000, flag12=6000, z2=1, z3=1000000, z4=1000000,
                   z5=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t406006100_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag8=flag8, flag9=flag9, flag10=flag10, flag11=flag11, flag12=flag12, z2=z2, z3=z3,
                             z4=z4, z5=z5, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag5):
            """State 3"""
            Label('L0')
            call = t406006100_x9(flag5=flag5, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag5):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag6) or GetEventFlag(flag7):
            """State 2"""
            call = t406006100_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag5):
                Goto('L0')
            elif not GetEventFlag(flag6) and not GetEventFlag(flag7):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t406006100_x36() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t406006100_x24():
    """State 0,1"""
    assert t406006100_x25()
    """State 2"""
    return 0

def t406006100_x25():
    """State 0,1"""
    assert t406006100_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t406006100_x26():
    """State 0,1"""
    call = t406006100_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t406006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t406006100_x27():
    """State 0,1"""
    call = t406006100_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t406006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t406006100_x28():
    """State 0,1"""
    call = t406006100_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t406006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t406006100_x29():
    """State 0,1"""
    call = t406006100_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t406006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t406006100_x30(text4=_, flag14=_, mode6=1):
    """State 0,5"""
    assert t406006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag14, FlagState.On)
    """State 6"""
    return 0

def t406006100_x31(text3=_, mode5=1):
    """State 0,4"""
    assert t406006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t406006100_x32(text2=_, flag13=_, mode4=1):
    """State 0,5"""
    assert t406006100_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag13, FlagState.On)
    """State 6"""
    return 0

def t406006100_x33(text1=106100000, mode3=1):
    """State 0,4"""
    assert t406006100_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:106100000:"My good Lord."
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t406006100_x34():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t406006100_x35():
    """State 0,1"""
    assert t406006100_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t406006100_x36():
    """State 0,1"""
    assert t406006100_x1()
    """State 2"""
    return 0

def t406006100_x37():
    """State 0,1"""
    if CheckSpecificPersonGenericDialogIsOpen(0):
        """State 2"""
        ForceCloseGenericDialog()
    else:
        pass
    """State 3"""
    if CheckSpecificPersonMenuIsOpen(-1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0):
        """State 4"""
        ForceCloseMenu()
    else:
        pass
    """State 5"""
    return 0

def t406006100_x38(action1=_, action2=_):
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    AddTalkListData(1, action1, -1)
    AddTalkListData(2, action2, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,8"""
        return 0
    elif GetTalkListEntryResult() == 2:
        """State 6,9"""
        return 1
    else:
        """State 7,10"""
        return 2

def t406006100_x39():
    """State 0,32"""
    if not GetEventFlag(2054390800):
        """State 33,1"""
        if not GetEventFlag(2049399725):
            """State 2,3"""
            if not GetEventFlag(2049399706):
                """State 4,35"""
                # talk:106010000:"Warrior true."
                # talk:106010001:"Picture yourself. Feasting upon a dragon's essence."
                # talk:106010002:"On the throbbing heart of the oldest, vilest dragon of them all."
                # talk:106010003:"It would be the purest form of Communion."
                # talk:106010004:"The fullest sating of your hunger,"
                # talk:106010005:"and your consummation, as a dragon whole."
                assert t406006100_x30(text4=106010000, flag14=2049399706, mode6=1)
            else:
                """State 7,8"""
                if not GetEventFlag(2049399728):
                    """State 9,37"""
                    # talk:106022000:"Warrior true. Do you feel the hunger?"
                    # talk:106022001:"Then why not feast upon a dragon's essence."
                    # talk:106022002:"On the throbbing heart of the oldest, vilest dragon of them all."
                    assert t406006100_x30(text4=106022000, flag14=2049399709, mode6=1)
                else:
                    """State 10,38"""
                    # talk:106025000:"Warrior true. What is it that you need?"
                    assert t406006100_x30(text4=106025000, flag14=2049399710, mode6=1)
                    """State 39"""
                    assert t406006100_x43()
                    Goto('L2')
            """State 46"""
            # action:24060000:"Devour draconic essence"
            # action:24060001:"Do not partake"
            call = t406006100_x38(action1=24060000, action2=24060001)
            if call.Get() == 0:
                """State 15,43"""
                # talk:106020000:"Yes, as it should be."
                # talk:106020001:"Now, seek the jagged peak."
                # talk:106020002:"There you will find Bayle, the oldest, and vilest, of all dragons."
                # talk:106020003:"Landbound warrior. Follow your desire, and slay the foul beast."
                # talk:106020004:"Devour its throbbing heart."
                # talk:106020005:"I will grant you the strength required."
                # talk:106020006:"In the name of my lord, Placidusax."
                assert t406006100_x30(text4=106020000, flag14=2049399707, mode6=1)
                """State 45"""
                SetEventFlag(2049392704, FlagState.On)
                SetEventFlag(2049392707, FlagState.On)
                call = t406006100_x47(flag1=2049399703, flag2=2049399704, flag3=2049399705, z1=2049390700)
                if call.Done():
                    """State 44"""
                    call = t406006100_x50()
                    def ExitPause():
                        SetEventFlag(2049392704, FlagState.Off)
                        SetEventFlag(2049392707, FlagState.Off)
                    if call.Done():
                        pass
                    elif not GetEventFlag(2049392704) or not GetEventFlag(2049392707):
                        """State 23"""
                        Label('L0')
                        """State 24"""
                        # goods:2002100:Ancient Dragon's Blessing
                        if ComparePlayerInventoryNumber(ItemType.Goods, 2002100, CompareType.Equal, 1, False):
                            """State 25"""
                            pass
                        else:
                            """State 26"""
                            Goto('L2')
                elif not GetEventFlag(2049392704) or not GetEventFlag(2049392707):
                    Goto('L0')
                """State 5"""
                SetEventFlag(2049399728, FlagState.On)
            elif call.Get() == 1:
                """State 16,36"""
                # talk:106021000:"Perhaps you have yet to feel true want."
                # talk:106021001:"I am patient."
                # talk:106021002:"There will come a day when hunger knocks."
                assert t406006100_x30(text4=106021000, flag14=2049399708, mode6=1)
            elif call.Get() == 2:
                """State 6,28"""
                if not GetEventFlag(2049399708):
                    """State 29,27"""
                    SetEventFlag(2049399706, FlagState.Off)
                else:
                    """State 30"""
                    pass
        else:
            """State 11,47"""
            Label('L1')
            # talk:106050100:"..."
            assert t406006100_x31(text3=106050100, mode5=1)
            """State 12"""
            # goods:2002140:Thiollier's Concoction
            if (not GetEventFlag(2049399722) and ComparePlayerInventoryNumber(ItemType.Goods, 2002140, CompareType.Greater,
                0, False) and not GetEventFlag(2054390800)):
                """State 13,42"""
                assert t406006100_x34()
                """State 40"""
                # action:24060002:"Use Thiollier's concoction"
                # action:24060003:"Leave"
                call = t406006100_x38(action1=24060002, action2=24060003)
                if call.Get() == 0:
                    """State 17,20"""
                    SetEventFlag(2049399735, FlagState.Off)
                    """State 21"""
                    # goods:2002140:Thiollier's Concoction
                    PlayerEquipmentQuantityChange(ItemType.Goods, 2002140, -1)
                    RequestAnimation(90209, 10000)
                    """State 31"""
                    SetEventFlag(2049399722, FlagState.On)
                    assert GetCurrentStateElapsedTime() > 3.5
                    """State 41"""
                    # talk:106051000:"Ah..."
                    assert t406006100_x32(text2=106051000, flag13=2049399715, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
                    Goto('L2')
                elif call.Get() == 1:
                    """State 18"""
                    pass
                elif call.Get() == 2:
                    """State 19"""
                    pass
            else:
                """State 14"""
                pass
            """State 22"""
            SetEventFlag(2049392701, FlagState.On)
    else:
        """State 34"""
        Goto('L1')
    """State 48"""
    Label('L2')
    return 0

def t406006100_x40():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(4305):
            """State 2,4"""
            if not GetEventFlag(2054390800):
                """State 5"""
                pass
            else:
                """State 6,7"""
                if GetEventFlag(2049399722):
                    """State 8"""
                    pass
                else:
                    """State 9,19"""
                    # actionbutton:6000:"Talk"
                    assert (t406006100_x0(actionbutton1=6000, flag9=6001, flag15=6000, flag16=6000, flag17=6000,
                            flag18=6000, flag8=6000))
                    Goto('L0')
            """State 18"""
            call = t406006100_x46()
            if call.Get() == 0:
                break
            elif call.Get() == 1:
                """State 15,14"""
                assert GetEventFlag(4306)
                continue
            elif (GetDistanceToPlayer() > 5 and GetEventFlag(2049399706) and not GetEventFlag(2049399728) and not
                  GetEventFlag(2049399708)):
                """State 11,10"""
                SetEventFlag(2049399706, FlagState.Off)
        else:
            """State 3,17"""
            # actionbutton:6000:"Talk"
            call = t406006100_x0(actionbutton1=6000, flag9=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000,
                                 flag8=2049399743)
            if call.Done():
                pass
            elif GetDistanceToPlayer() > 5 and GetEventFlag(2049392711):
                """State 13,12"""
                SetEventFlag(2049392711, FlagState.Off)
        """State 20"""
        Label('L0')
        return 0
    """State 16"""
    Goto('L0')

def t406006100_x41():
    """State 0"""
    while True:
        """State 30"""
        # actionbutton:6000:"Talk"
        call = t406006100_x0(actionbutton1=6000, flag9=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000,
                             flag8=2049399722)
        if call.Done():
            break
        elif (not GetEventFlag(2049392701) and not GetEventFlag(2049392702) and not GetEventFlag(2049399722) and
              GetDistanceToPlayer() < 30 and GetEventFlag(2049399725) and not GetEventFlag(2049392710)):
            """State 1"""
            assert not DoesPlayerHaveSpEffect(100690)
            """State 4"""
            SetEventFlag(2049392701, FlagState.On)
            """State 9"""
            if not GetEventFlag(2049392700):
                """State 10,15"""
                if not GetEventFlag(2049399716):
                    """State 16"""
                    pass
                else:
                    """State 17,19"""
                    if GetEventFlag(2049392712):
                        """State 20,22"""
                        SetEventFlag(2049392712, FlagState.Off)
                    else:
                        """State 21,18"""
                        SetEventFlag(2049392712, FlagState.On)
                        continue
                """State 31"""
                # talk:106050000:"My dear lord, Placidusax."
                # talk:106050001:"Tonight, like every night, my solace is yours."
                # talk:106050002:"May it grant you sleep, in your place beyond time."
                assert t406006100_x32(text2=106050000, flag13=2049399716, mode4=1)
                """State 5"""
                SetEventFlag(2049392700, FlagState.On)
                """State 24"""
                if CheckSpecificPersonTalkHasEnded(0):
                    """State 26"""
                    continue
                elif GetDistanceToPlayer() > 34:
                    """State 23,33"""
                    assert t406006100_x34()
                    continue
            else:
                """State 11"""
                continue
        elif (not GetEventFlag(2049392702) and not GetEventFlag(2049392701) and GetEventFlag(2049399722) and GetDistanceToPlayer()
              < 30 and not GetEventFlag(4306) and not GetEventFlag(2049392710)):
            """State 3"""
            assert not DoesPlayerHaveSpEffect(100690)
            """State 12"""
            if not GetEventFlag(2049399718):
                """State 13"""
                assert GetCurrentStateElapsedTime() > 3
            else:
                """State 14"""
                pass
            """State 6"""
            SetEventFlag(2049392701, FlagState.On)
            """State 32"""
            # talk:106060000:"..."
            assert t406006100_x32(text2=106060000, flag13=2049399718, mode4=1)
            """State 25"""
            if CheckSpecificPersonTalkHasEnded(0):
                """State 28"""
                continue
            elif GetDistanceToPlayer() > 34:
                """State 27,34"""
                assert t406006100_x34()
                continue
        elif not GetEventFlag(2049392702) and GetEventFlag(2049392701) and CheckSpecificPersonTalkHasEnded(0):
            """State 2"""
            pass
        elif GetDistanceToPlayer() > 34:
            """State 29"""
            pass
        """State 7"""
        SetEventFlag(2049392702, FlagState.On)
        """State 8"""
        SetEventFlag(2049392701, FlagState.Off)
    """State 35"""
    return 0

def t406006100_x42():
    """State 0"""
    while True:
        """State 23"""
        # actionbutton:6000:"Talk"
        call = t406006100_x0(actionbutton1=6000, flag9=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000,
                             flag8=2049399722)
        if call.Done():
            break
        elif (not GetEventFlag(2049392701) and not GetEventFlag(2049392702) and not GetEventFlag(2049399722) and
              GetDistanceToPlayer() < 30 and GetEventFlag(2049399725) and not GetEventFlag(2049392710)):
            """State 1"""
            assert not DoesPlayerHaveSpEffect(100690)
            """State 3"""
            SetEventFlag(2049392701, FlagState.On)
            """State 7"""
            if not GetEventFlag(2049392700):
                """State 9,11"""
                if not GetEventFlag(2049399716):
                    """State 12"""
                    pass
                else:
                    """State 13,15"""
                    if GetEventFlag(2049392712):
                        """State 16,18"""
                        SetEventFlag(2049392712, FlagState.Off)
                    else:
                        """State 17,14"""
                        SetEventFlag(2049392712, FlagState.On)
                        continue
                """State 24"""
                # talk:106050000:"My dear lord, Placidusax."
                # talk:106050001:"Tonight, like every night, my solace is yours."
                # talk:106050002:"May it grant you sleep, in your place beyond time."
                assert t406006100_x32(text2=106050000, flag13=2049399716, mode4=1)
                """State 10"""
                SetEventFlag(2049392700, FlagState.On)
                """State 20"""
                if CheckSpecificPersonTalkHasEnded(0):
                    """State 21"""
                    pass
                elif GetDistanceToPlayer() > 34:
                    """State 22,25"""
                    assert t406006100_x34()
            else:
                """State 8"""
                pass
        elif not GetEventFlag(2049392702) and GetEventFlag(2049392701) and CheckSpecificPersonTalkHasEnded(0):
            """State 2,4"""
            Label('L0')
            SetEventFlag(2049392702, FlagState.On)
            """State 5"""
            SetEventFlag(2049392701, FlagState.Off)
        elif GetDistanceToPlayer() > 34:
            """State 19"""
            Goto('L0')
    """State 26"""
    Label('L1')
    return 0
    """Unused"""
    """State 6"""
    Goto('L1')

def t406006100_x43():
    """State 0,10"""
    ClearPreviousMenuSelection()
    while True:
        """State 1"""
        ClearTalkListData()
        """State 2"""
        # goods:2002100:Ancient Dragon's Blessing
        # action:24061000:"Ask for power"
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 2002100, CompareType.Equal, 0, False) and not GetEventFlag(2049392703),
                          1, 24061000, -1)
        # action:24061001:"Ask about Bayle"
        AddTalkListData(2, 24061001, -1)
        # action:24061002:"Ask about Igon"
        AddTalkListData(3, 24061002, 2048429219)
        # action:24061003:"Leave"
        AddTalkListData(4, 24061003, -1)
        """State 3"""
        ShowShopMessage(TalkOptionsType.Regular)
        """State 4"""
        if GetTalkListEntryResult() == 1:
            break
        elif GetTalkListEntryResult() == 2:
            """State 6,11"""
            # talk:106030000:"In a time long past, Bayle turned upon the Dragonlord."
            # talk:106030001:"The foul traitor assailed our master and inflicted a grievous wound, only to make a hasty retreat."
            # talk:106030002:"...Becoming a sworn enemy of the brood."
            # talk:106030003:"Since that day, Bayle and his bloodline—the drakes— have served as sacrifices for Dragon Communion."
            # talk:106030004:"Landbound warrior. My lord, Placidusax, has shown your kind what must be done."
            # talk:106030005:"Seek communion. Sate your boundless appetite."
            # talk:106030006:"Feel the euphoria of a dragon's essence taking root in your meagre frame."
            assert t406006100_x30(text4=106030000, flag14=2049399713, mode6=1)
            continue
        elif GetTalkListEntryResult() == 3:
            """State 7,12"""
            # talk:106040000:"I remember that name well."
            # talk:106040001:"The broken drake warrior."
            # talk:106040002:"Driven by bottomless hunger and fiery ambition."
            # talk:106040003:"Precisely what the Dragonlord envisaged."
            # talk:106040004:"for men who partake in Dragon Communion."
            # talk:106040005:"The mad hunger and fierceness of spirit that only flows from those young and short of sight."
            # talk:106040006:"He rather reminds me of Bayle, in fact."
            # talk:106040007:"Such thoughts are unfathomable to ones as old as we."
            assert t406006100_x30(text4=106040000, flag14=2049399714, mode6=1)
            continue
        elif GetTalkListEntryResult() == 4 or GetTalkListEntryResult() == 0:
            """State 8"""
            pass
        """State 16"""
        Label('L0')
        return 0
    """State 5,13"""
    # talk:106026000:"Very well."
    # talk:106026001:"If you hunger for Dragon Communion,"
    # talk:106026002:"and seek to slay Bayle, the vilest of dragons,"
    # talk:106026003:"then I shall grant you strength time and again."
    # talk:106026004:"In the name of my lord, Placidusax."
    assert t406006100_x30(text4=106026000, flag14=2049399712, mode6=1)
    """State 14"""
    SetEventFlag(2049392704, FlagState.On)
    SetEventFlag(2049392707, FlagState.On)
    call = t406006100_x47(flag1=2049399703, flag2=2049399704, flag3=2049399705, z1=2049390700)
    if call.Done():
        """State 15"""
        call = t406006100_x50()
        def ExitPause():
            SetEventFlag(2049392704, FlagState.Off)
            SetEventFlag(2049392707, FlagState.Off)
        if call.Done() and GetWhetherChrEventAnimHasEnded(10000):
            Goto('L0')
        elif not GetEventFlag(2049392704) or not GetEventFlag(2049392707):
            pass
    elif not GetEventFlag(2049392704) or not GetEventFlag(2049392707):
        pass
    """State 9"""
    assert GetWhetherChrEventAnimHasEnded(10000)
    Goto('L0')

def t406006100_x44():
    """State 0,1"""
    if GetEventFlag(4305):
        """State 2,4"""
        def WhilePaused():
            RequestAnimation(90300, -1)
            RequestAnimationIf(GetEventFlag(2049399725) and not GetEventFlag(2049399722), 90305, -1)
            RequestAnimationIf(GetEventFlag(2049399725) and GetEventFlag(2049399722), 90310, -1)
        assert t406006100_x39()
    elif GetEventFlag(4306):
        """State 3,5"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t406006100_x45()
    """State 6"""
    return 0

def t406006100_x45():
    """State 0,1"""
    if not GetEventFlag(2049399738):
        """State 3,26"""
        # talk:106070000:"I have broken my pledge."
        # talk:106070001:"I succumbed to the deep slumber..."
        # talk:106070002:"...that was meant for my Lord."
        # talk:106070003:"Twas a craven act! Of a foul and lowly beast!"
        # talk:106070004:"Forgive me, good warrior."
        # talk:106070005:"My Lord will no longer look upon me."
        # talk:106070006:"I have fallen from grace. An old dragon no longer."
        # talk:106070007:"Go on, leave me be."
        assert t406006100_x30(text4=106070000, flag14=2049399738, mode6=1)
    else:
        """State 4,13"""
        if not GetEventFlag(2054390800):
            """State 14,32"""
            # talk:106071000:"Go on, leave me be."
            # talk:106071001:"My Lord will no longer look upon me."
            assert t406006100_x30(text4=106071000, flag14=2049399739, mode6=1)
        else:
            """State 15,16"""
            if not GetEventFlag(2049399741):
                """State 17,33"""
                # talk:106072000:"Ahh, finally, our wish is granted."
                # talk:106072001:"Our dream, long yearned for, has come to pass."
                # talk:106072002:"My Lord was blessed with great insight."
                # talk:106072003:"He saw in the insatiable hunger and fierce spirit of man,"
                # talk:106072004:"the very things that would fell Bayle, our wretched nemesis."
                # talk:106072005:"Warrior, you soar with the strength of dragons."
                assert (t406006100_x30(text4=106072000, flag14=2049399741, mode6=1) and GetCurrentStateElapsedFrames()
                        > 1)
                """State 22"""
                SetEventFlag(2049399727, FlagState.On)
                """State 34"""
                # lot:107020:Dragonbolt of Florissax
                assert t406006100_x3(lot1=107020) and not IsMenuOpen(MenuType.Bonfire)
                """State 35"""
                # talk:106072100:"Whereas I am fallen. Leave me be."
                assert t406006100_x30(text4=106072100, flag14=2049399745, mode6=1)
            else:
                """State 18,2"""
                if not GetEventFlag(2049399740):
                    """State 5,27"""
                    # talk:106073000:"Good warrior, leave me be."
                    # talk:106073001:"I can call myself an old dragon no longer."
                    assert t406006100_x30(text4=106073000, flag14=2049399749, mode6=1)
                else:
                    """State 6,7"""
                    if not GetEventFlag(2049399742):
                        """State 8,28"""
                        # talk:106090000:"..."
                        # talk:106090001:"On second thought,"
                        # talk:106090002:"I believe you do owe me something for the transgression."
                        # talk:106090003:"On a mere whim, you've stripped me of my one and only Lord."
                        # talk:106090004:"As such, I require another—you."
                        # talk:106090005:"One day, may you become a dragon whole, a Lord of your own making."
                        # talk:106090006:"Lead me, and I will follow."
                        # talk:106090007:"My good Lord."
                        def WhilePaused():
                            RequestAnimationIf(GetCurrentStateElapsedTime() > 3, 90300, -1)
                        assert t406006100_x30(text4=106090000, flag14=2049399742, mode6=1)
                    else:
                        """State 9,29"""
                        # talk:106091000:"My good Lord."
                        # talk:106091001:"Let me join you on your journey."
                        assert t406006100_x30(text4=106091000, flag14=2049399744, mode6=1)
                    """State 36"""
                    # action:24060006:"Take her with you"
                    # action:24060007:"Leave"
                    call = t406006100_x38(action1=24060006, action2=24060007)
                    if call.Get() == 0:
                        """State 19,25"""
                        SetEventFlag(2049392711, FlagState.On)
                        """State 23"""
                        SetEventFlag(2049399743, FlagState.On)
                        SetUpdateDistance(35)
                        assert GetCurrentStateElapsedTime() > 5
                        """State 24"""
                        SetEventFlag(2049392711, FlagState.Off)
                        Goto('L0')
                    elif call.Get() == 1:
                        """State 20"""
                        Goto('L0')
                    elif call.Get() == 2:
                        """State 21"""
                        Goto('L0')
            """State 30"""
            # action:24060004:"Confess to putting her to sleep"
            # action:24060005:"Leave"
            call = t406006100_x38(action1=24060004, action2=24060005)
            if call.Get() == 0:
                """State 10,31"""
                # talk:106080000:"Is that the truth?"
                # talk:106080001:"Never, in all my years..."
                # talk:106080002:"How could you inflict such cruelty?"
                # talk:106080003:"No, that is not for me to judge."
                # talk:106080004:"Whatever your hand in it, it was I who succumbed to the sweetness of slumber."
                # talk:106080005:"The fault lies with me."
                # talk:106080006:"I may be fallen, but I need not surrender my honour."
                assert t406006100_x30(text4=106080000, flag14=2049399740, mode6=1)
            elif call.Get() == 1:
                """State 11"""
                pass
            elif call.Get() == 2:
                """State 12"""
                pass
    """State 39"""
    Label('L0')
    return 0
    """Unused"""
    """State 37"""
    # talk:106100000:"My good Lord."
    t406006100_x31(text3=106100000, mode5=1)
    Quit()
    """State 38"""
    # talk:106100000:"My good Lord."
    t406006100_x33(text1=106100000, mode3=1)
    Quit()

def t406006100_x46():
    """State 0,1"""
    if GetEventFlag(2049399728):
        """State 3,10"""
        if not GetEventFlag(2049399722):
            """State 11,7"""
            if GetEventFlag(2049399725):
                """State 8,2"""
                # goods:2002140:Thiollier's Concoction
                if ComparePlayerInventoryNumber(ItemType.Goods, 2002140, CompareType.Greater, 0, False):
                    """State 4"""
                    pass
                else:
                    """State 5,17"""
                    call = t406006100_x42()
                    def WhilePaused():
                        GiveSpEffectToSelf(9625)
                    if call.Done():
                        Goto('L1')
                    elif not GetEventFlag(2049399725):
                        """State 13"""
                        Goto('L1')
            else:
                """State 9,18"""
                Label('L0')
                # actionbutton:6000:"Talk"
                assert (t406006100_x0(actionbutton1=6000, flag9=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000,
                        flag8=6000))
                Goto('L1')
        elif GetEventFlag(2049399734):
            """State 15,20"""
            return 1
        else:
            """State 12"""
            pass
        """State 16"""
        call = t406006100_x41()
        def WhilePaused():
            GiveSpEffectToSelf(9625)
        if call.Done():
            pass
        # goods:2002140:Thiollier's Concoction
        elif ((not GetEventFlag(2049399722) and ComparePlayerInventoryNumber(ItemType.Goods, 2002140, CompareType.Equal,
              0, False)) or GetEventFlag(4306)):
            """State 14"""
            pass
    else:
        """State 6"""
        Goto('L0')
    """State 19"""
    Label('L1')
    return 0

def t406006100_x47(flag1=2049399703, flag2=2049399704, flag3=2049399705, z1=2049390700):
    """State 0"""
    while True:
        """State 2"""
        if GetEventFlag(flag1):
            """State 8,11"""
            call = t406006100_x49(flag4=2049399705)
            if call.Done():
                pass
            elif not GetEventFlag(flag1):
                break
        elif GetEventFlag(flag3):
            """State 9"""
            break
    """State 3,4"""
    if not GetEventFlag(flag3):
        """State 6"""
        while True:
            """State 1"""
            assert GetEventFlag(flag2)
            """State 10"""
            call = t406006100_x48(z1=z1)
            if call.Done():
                pass
            elif not GetEventFlag(flag2):
                break
        """State 7"""
    else:
        """State 5"""
        pass
    """State 12"""
    return 0

def t406006100_x48(z1=2049390700):
    """State 0"""
    while True:
        """State 1"""
        def WhilePaused():
            TurnCharacterToFaceEntity(90011, 10000, z1, -1)
        assert GetCurrentStateElapsedFrames() > 1
    """Unused"""
    """State 2"""
    return 0

def t406006100_x49(flag4=2049399705):
    """State 0"""
    while True:
        """State 5,3"""
        if GetRelativeAngleBetweenSelfAndPlayer() < 40:
            """State 1,4"""
            SetEventFlag(flag4, FlagState.On)
        else:
            """State 2,6"""
            SetEventFlag(flag4, FlagState.Off)
    """Unused"""
    """State 7"""
    return 0

def t406006100_x50():
    """State 0,1"""
    assert GetEventFlag(2049392705) and GetEventFlag(2049392708)
    """State 2"""
    assert GetCurrentStateElapsedTime() > 4
    """State 4"""
    SetEventFlag(2049392703, FlagState.On)
    """State 5"""
    # lot:107000:Ancient Dragon's Blessing
    assert t406006100_x3(lot1=107000) and GetCurrentStateElapsedTime() > 3.55
    """State 6"""
    return 0
    """Unused"""
    """State 3"""
    GiveSpEffectToPlayer(3950)
    Quit()

