# -*- coding: utf-8 -*-
def t417002101_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t417002101_x6(flag3=4423, flag4=4421, flag5=4422, val1=5, val2=35, val3=35, val4=30, val5=55, actionbutton1=6000,
                  flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t417002101_1000():
    """State 0,2,3"""
    assert t417002101_x38()
    """State 1"""
    EndMachine(1000)
    Quit()

def t417002101_1001():
    """State 0,2,3"""
    assert t417002101_x39()
    """State 1"""
    EndMachine(1001)
    Quit()

def t417002101_1101():
    """State 0,2,3"""
    assert t417002101_x40()
    """State 1"""
    EndMachine(1101)
    Quit()

def t417002101_1102():
    """State 0,2,3"""
    t417002101_x41()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t417002101_1103():
    """State 0,2,3"""
    assert t417002101_x42()
    """State 1"""
    EndMachine(1103)
    Quit()

def t417002101_2000():
    """State 0,2,3"""
    assert t417002101_x43()
    """State 1"""
    EndMachine(2000)
    Quit()

def t417002101_x0(actionbutton1=6000, flag7=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000, flag6=_):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag7) or GetEventFlag(flag12) or GetEventFlag(flag13) or GetEventFlag(flag14) or
                GetEventFlag(flag15))
        """State 4"""
        assert not GetEventFlag(flag6)
        """State 2"""
        if (GetEventFlag(flag6) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag7) and not GetEventFlag(flag12) and not GetEventFlag(flag13)
            and not GetEventFlag(flag14) and not GetEventFlag(flag15))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t417002101_x1():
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

def t417002101_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t417002101_x3(lot1=106000):
    """State 0,1"""
    # lot:106000:Golden Lion Shield
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t417002101_x4(val2=35, val3=35):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t417002101_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t417002101_x1()
    else:
        """State 4,7"""
        call = t417002101_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t417002101_x1()
    """State 9"""
    return 0

def t417002101_x5():
    """State 0,1"""
    assert t417002101_x1()
    """State 2"""
    return 0

def t417002101_x6(flag3=4423, flag4=4421, flag5=4422, val1=5, val2=35, val3=35, val4=30, val5=55, actionbutton1=6000,
                  flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t417002101_x23(flag3=flag3, flag4=flag4, flag5=flag5, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9,
                              flag10=flag10, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t417002101_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t417002101_x7(val1=5, val2=35, val3=35, val4=30, val5=55, actionbutton1=6000, flag6=6000, flag7=6001, flag8=6000,
                  flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t417002101_x10(actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t417002101_x14(val1=val1, z1=z1)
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
        elif GetEventFlag(flag10):
            Goto('L0')
        elif GetEventFlag(flag8) and not GetEventFlag(flag9) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t417002101_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t417002101_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t417002101_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t417002101_x8(val2=35, val3=35):
    """State 0,1"""
    call = t417002101_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t417002101_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t417002101_x9(flag3=4423, val2=35, val3=35):
    """State 0,8"""
    assert t417002101_x35()
    """State 1"""
    if GetEventFlag(flag3):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t417002101_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t417002101_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t417002101_x10(actionbutton1=6000, flag6=6000, flag7=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t417002101_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t417002101_x0(actionbutton1=actionbutton1, flag7=flag7, flag12=6000, flag13=6000, flag14=6000,
                flag15=6000, flag6=flag6))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t417002101_x11(machine1=_, val6=_):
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

def t417002101_x12(val2=35, val3=35):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t417002101_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t417002101_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t417002101_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t417002101_x13():
    """State 0,1"""
    assert t417002101_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t417002101_x14(val1=5, z1=1):
    """State 0,2"""
    assert t417002101_x24()
    """State 1"""
    call = t417002101_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t417002101_x26()
    """State 4"""
    return 0

def t417002101_x15():
    """State 0,1"""
    assert t417002101_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t417002101_x16(val5=55):
    """State 0,1"""
    call = t417002101_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t417002101_x27()
    """State 3"""
    return 0

def t417002101_x17():
    """State 0,1"""
    assert t417002101_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t417002101_x18(val2=35, val3=35):
    """State 0,5"""
    assert t417002101_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t417002101_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t417002101_x29()
    """Unused"""
    """State 6"""
    return 0

def t417002101_x19():
    """State 0,2"""
    call = t417002101_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t417002101_x20():
    """State 0,1"""
    assert t417002101_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t417002101_x21():
    """State 0,1"""
    assert t417002101_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t417002101_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t417002101_x23(flag3=4423, flag4=4421, flag5=4422, val1=5, val2=35, val3=35, val4=30, val5=55, actionbutton1=6000,
                   flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t417002101_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag3):
            """State 3"""
            Label('L0')
            call = t417002101_x9(flag3=flag3, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag4) or GetEventFlag(flag5):
            """State 2"""
            call = t417002101_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag3):
                Goto('L0')
            elif not GetEventFlag(flag4) and not GetEventFlag(flag5):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t417002101_x34() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t417002101_x24():
    """State 0,1"""
    assert t417002101_x25()
    """State 2"""
    return 0

def t417002101_x25():
    """State 0,1"""
    assert t417002101_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t417002101_x26():
    """State 0,1"""
    call = t417002101_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t417002101_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t417002101_x27():
    """State 0,1"""
    call = t417002101_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t417002101_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t417002101_x28():
    """State 0,1"""
    call = t417002101_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t417002101_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t417002101_x29():
    """State 0,1"""
    call = t417002101_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t417002101_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t417002101_x30(text2=_, flag11=_, mode4=1):
    """State 0,5"""
    assert t417002101_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag11, FlagState.On)
    """State 6"""
    return 0

def t417002101_x31(text1=_, mode3=1):
    """State 0,4"""
    assert t417002101_x32() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t417002101_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t417002101_x33():
    """State 0,1"""
    assert t417002101_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t417002101_x34():
    """State 0,1"""
    assert t417002101_x1()
    """State 2"""
    return 0

def t417002101_x35():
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

def t417002101_x36(action1=_, action2=_):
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

def t417002101_x37(flag1=21012733, flag2=21012734):
    """State 0,1"""
    SetEventFlag(flag2, FlagState.On)
    """State 2"""
    SetEventFlag(flag1, FlagState.Off)
    """State 3"""
    return 0

def t417002101_x38():
    """State 0,1"""
    if GetEventFlag(4425):
        """State 2,5"""
        call = t417002101_x44()
        def WhilePaused():
            RequestAnimation(90300, -1)
        if call.Done():
            pass
        elif GetEventFlag(2046422720):
            """State 4,7"""
            assert t417002101_x2()
    elif GetEventFlag(4426):
        """State 3,6"""
        GiveSpEffectToSelf(9921)
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t417002101_x45()
    """State 8"""
    return 0

def t417002101_x39():
    """State 0,1,2"""
    # talk:117250000:"What a pitiful place to meet your end."
    # talk:117250001:"A warrior should know—any fight might be your last."
    assert t417002101_x31(text1=117250000, mode3=1)
    """State 3"""
    return 0

def t417002101_x40():
    """State 0,8"""
    SetEventFlag(21012782, FlagState.On)
    GiveSpEffectToSelf(9920)
    """State 9"""
    SetEventFlag(21012783, FlagState.On)
    """State 5"""
    if GetDistanceToPlayer() < 10:
        """State 6,1"""
        if not GetEventFlag(21012731):
            """State 2,3"""
            SetEventFlag(21012731, FlagState.On)
            """State 10"""
            # talk:117210000:"Ngh!"
            # talk:117210001:"What's the matter with you?"
            assert t417002101_x31(text1=117210000, mode3=1)
        else:
            """State 4"""
            pass
    else:
        """State 7"""
        pass
    """State 11"""
    return 0

def t417002101_x41():
    """State 0,18"""
    assert t417002101_x32()
    """State 9"""
    assert GetDistanceToPlayer() < 10
    """State 10,2"""
    if not GetEventFlag(21019352):
        """State 3,7"""
        SetEventFlag(21019352, FlagState.On)
        """State 6"""
        SetEventFlag(21012730, FlagState.On)
        """State 14"""
        if not GetEventFlag(21019371):
            """State 15,19"""
            # talk:117230000:"Looking for a fight, are you."
            # talk:117230001:"Fine by me."
            # talk:117230002:"Those squirmy little letters were driving me mad."
            # talk:117230003:"And I've vigour to spare."
            assert t417002101_x31(text1=117230000, mode3=1)
        else:
            """State 16,20"""
            # talk:117240000:"Looking for a fight, are you."
            # talk:117240001:"Haven't you any patience whatsoever?"
            # talk:117240002:"No matter. I could do with a warm-up."
            assert t417002101_x31(text1=117240000, mode3=1)
        """State 17,11"""
        if CheckSpecificPersonTalkHasEnded(0):
            """State 12"""
            pass
        elif GetDistanceToPlayer() > 12:
            """State 13,21"""
            assert t417002101_x32()
    elif not GetEventFlag(21012730):
        """State 4,8"""
        SetEventFlag(21012730, FlagState.On)
    else:
        """State 5"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 22"""
    return 0

def t417002101_x42():
    """State 0,1,2"""
    # talk:117260000:"What's the matter with you..."
    # talk:117260001:"Lady Leda, beware."
    assert t417002101_x31(text1=117260000, mode3=1)
    """State 3"""
    return 0

def t417002101_x43():
    """State 0,6"""
    if GetEntityID() < 21010720:
        """State 7"""
        while True:
            """State 1"""
            if not GetEventFlag(21019371) and GetEventFlag(4426) and not GetEventFlag(21012739) and not GetEventFlag(21012783):
                """State 2,20"""
                call = t417002101_x53()
                if call.Done():
                    break
                elif GetEventFlag(21012737) and GetDistanceToPlayer() > 12:
                    """State 4,21"""
                    assert t417002101_x54()
                    continue
                elif GetDistanceToPlayer() > 5 and not GetEventFlag(21012782) and DoesSelfHaveSpEffect(9615):
                    """State 10,18"""
                    Label('L0')
                    """State 25"""
                    assert t417002101_x57()
                    continue
                elif GetDistanceToPlayer() > 12 and GetEventFlag(21012782) and DoesSelfHaveSpEffect(9615):
                    """State 11,12"""
                    SetEventFlag(21012782, FlagState.Off)
                    Goto('L0')
            elif GetEventFlag(21012739):
                """State 3"""
                pass
            elif GetEventFlag(21019371):
                """State 5"""
                pass
            elif GetEventFlag(21012783):
                """State 17"""
                pass
            """State 13,22"""
            # actionbutton:6000:"Talk"
            call = t417002101_x0(actionbutton1=6000, flag7=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000,
                                 flag6=6000)
            if call.Done():
                break
            elif GetEventFlag(21012737) and GetDistanceToPlayer() > 12:
                """State 9,23"""
                assert t417002101_x54()
            elif GetDistanceToPlayer() > 5 and not GetEventFlag(21012782) and DoesSelfHaveSpEffect(9615):
                """State 14,19"""
                Label('L1')
                """State 26"""
                assert t417002101_x57()
            elif GetDistanceToPlayer() > 12 and GetEventFlag(21012782) and DoesSelfHaveSpEffect(9615):
                """State 15,16"""
                SetEventFlag(21012782, FlagState.Off)
                Goto('L1')
    else:
        """State 8,24"""
        # actionbutton:6000:"Talk"
        assert (t417002101_x0(actionbutton1=6000, flag7=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000,
                flag6=2046422720))
    """State 27"""
    return 0

def t417002101_x44():
    """State 0,1"""
    if not GetEventFlag(4927):
        """State 2,4"""
        assert t417002101_x46()
    else:
        """State 3,5"""
        assert t417002101_x49()
    """State 6"""
    return 0

def t417002101_x45():
    """State 0,10"""
    SetEventFlag(21012783, FlagState.On)
    """State 1"""
    if GetEventFlag(21012738):
        """State 5,8"""
        SetEventFlag(21012733, FlagState.On)
        """State 13"""
        # talk:117220000:"Are you done?"
        # talk:117220001:"Kindly Miquella's enchantment has expired."
        # talk:117220002:"It can be disorientating, to say the least."
        assert t417002101_x30(text2=117220000, flag11=21019367, mode4=1)
        """State 6"""
        SetEventFlag(21012738, FlagState.Off)
        """State 7"""
        SetEventFlag(21012739, FlagState.Off)
        """State 9"""
        SetEventFlag(21019360, FlagState.On)
    elif not GetEventFlag(21019371):
        """State 2,4"""
        SetEventFlag(21012733, FlagState.On)
        """State 11"""
        assert t417002101_x51()
    else:
        """State 3,12"""
        assert t417002101_x52()
    """State 14"""
    return 0

def t417002101_x46():
    """State 0,1"""
    if not GetEventFlag(2046429370):
        """State 2,4"""
        assert t417002101_x47()
    else:
        """State 3,5"""
        assert t417002101_x48()
    """State 6"""
    return 0

def t417002101_x47():
    """State 0,1"""
    if not GetEventFlag(2046429355):
        """State 3,8"""
        # talk:117010000:"Ahh, Lady Leda spoke of you."
        # talk:117010001:"You're that Tarnished. Guided here by Kindly Miquella. Weren't we all."
        # talk:117010002:"I am Freyja. I once fought alongside General Radahn."
        # talk:117010003:"In battle, you can be sure I'll hold my own."
        assert t417002101_x30(text2=117010000, flag11=2046429355, mode4=1)
        """State 2"""
        SetEventFlag(2046429371, FlagState.On)
    elif not GetEventFlag(2046429356) and GetEventFlag(4365):
        """State 4,9"""
        # talk:117011000:"Oh, another thing."
        # talk:117011001:"Did you speak to our dour little friend?"
        # talk:117011002:"If you've yet to do so, have him give you a map of the crosses' whereabouts."
        # talk:117011003:"You'll find more of them dotted about these lands."
        # talk:117011004:"They are Miquella the Kind's footprints."
        assert t417002101_x30(text2=117011000, flag11=2046429356, mode4=1)
    elif GetEventFlag(2046429376):
        """State 5,10"""
        Label('L0')
        # talk:117013000:"In battle, you can be sure I'll hold my own."
        assert t417002101_x30(text2=117013000, flag11=2046429358, mode4=1)
    elif not GetEventFlag(4365):
        """State 7"""
        Goto('L0')
    else:
        """State 6,11"""
        # talk:117012000:"If you've yet to do so, be sure to have our dour little friend share his map of crosses."
        # talk:117012001:"Assuming you intend to trace Kind Miquella's path..."
        assert t417002101_x30(text2=117012000, flag11=2046429357, mode4=1)
    """State 12"""
    return 0

def t417002101_x48():
    """State 0,1"""
    if not GetEventFlag(2046429363):
        """State 3"""
        assert t417002101_x55()
    else:
        """State 2"""
        assert t417002101_x56()
    """State 4"""
    return 0

def t417002101_x49():
    """State 0,1"""
    if not GetEventFlag(2046429371) and not GetEventFlag(2046429370):
        """State 13,26"""
        # talk:117041000:"Ah, Lady Leda spoke of you."
        # talk:117041001:"You're that Tarnished. Guided here by Kindly Miquella. Weren't we all."
        # talk:117041002:"I am Freyja. I once fought alongside General Radahn."
        # talk:117041003:"You picked quite the time to show up, with the enchantment having faded..."
        # talk:117041004:"No matter. If you happen to see Lady Leda,"
        # talk:117041005:"tell her that I'm striking out on my own."
        # talk:117041006:"Don't worry. I've no mind to cross any of you."
        # talk:117041007:"The guidance of Kind Miquella remains etched into my very flesh."
        # talk:117041008:"It's only, there's something that I must know."
        assert t417002101_x30(text2=117041000, flag11=2046429365, mode4=1)
        """State 2"""
        Label('L0')
        SetEventFlag(2046429371, FlagState.On)
        """State 24"""
        Label('L1')
        SetEventFlag(2046429373, FlagState.On)
    elif not GetEventFlag(2046429371) and GetEventFlag(2046429370):
        """State 14,27"""
        # talk:117042000:"Ahh, Lady Leda spoke of you."
        # talk:117042001:"You're that Tarnished. Guided here by Kindly Miquella. Weren't we all."
        # talk:117042002:"I am Freyja. I once fought alongside General Radahn."
        # talk:117042003:"You demonstrated great valour in battle."
        # talk:117042004:"But this wasn't the best time to show up, now the enchantment's faded..."
        # talk:117042005:"No matter. If you happen to see Lady Leda,"
        # talk:117042006:"tell her that I'm striking out on my own."
        # talk:117042007:"Don't worry. I've no mind to cross any of you."
        # talk:117042008:"The guidance of Kind Miquella remains etched into my very flesh."
        # talk:117042009:"It's only, there's something that I must know."
        assert t417002101_x30(text2=117042000, flag11=2046429365, mode4=1)
        Goto('L0')
    elif not GetEventFlag(2046429365):
        """State 15,28"""
        # talk:117040000:"Oh, there you are."
        # talk:117040001:"Good. If you happen to see Lady Leda,"
        # talk:117040002:"tell her that I'm striking out on my own."
        # talk:117040003:"Don't worry. I've no mind to cross any of you."
        # talk:117040004:"The guidance of Kind Miquella remains etched into my very flesh."
        # talk:117040005:"It's only, there's something that I must know."
        assert t417002101_x30(text2=117040000, flag11=2046429365, mode4=1)
        Goto('L1')
    else:
        """State 16,29"""
        # talk:117043000:"I'll be out on my own for some time."
        # talk:117043001:"There's something I must know."
        assert t417002101_x30(text2=117043000, flag11=2046429366, mode4=1)
    """State 4,3"""
    if not GetEventFlag(2046429368):
        """State 17,5"""
        SetEventFlag(2046429374, FlagState.On)
    else:
        """State 6"""
        pass
    """State 9,11"""
    if not GetEventFlag(2046429369):
        """State 18,30"""
        call = t417002101_x50()
        if call.Get() == 1:
            """State 19,31"""
            # talk:117050000:"Kindly Miquella spoke..."
            # talk:117050001:"of the vow he once made with General Radahn."
            # talk:117050002:"And...it is here the vow shall be honoured."
            # talk:117050003:"I am a Redmane."
            # talk:117050004:"I must know the nature of the vow."
            assert t417002101_x30(text2=117050000, flag11=2046429368, mode4=1)
            """State 7"""
            SetEventFlag(2046429374, FlagState.Off)
            """State 25"""
            SetEventFlag(2046429378, FlagState.On)
        elif call.Get() == 2:
            """State 20,8"""
            if not GetEventFlag(2046429370):
                """State 21,32"""
                # talk:117061000:"There is no need for concern."
                # talk:117061001:"I will be true to my word."
                # talk:117061002:"Though I do feel a hint of regret."
                # talk:117061003:"Lady Leda and honourable Ansbach are of a special breed."
                # talk:117061004:"How glorious it would have been, had we met in battle as sworn enemies."
                assert t417002101_x30(text2=117061000, flag11=2046429369, mode4=1)
            else:
                """State 22,33"""
                # talk:117060000:"There is no need for concern."
                # talk:117060001:"I will be true to my word."
                # talk:117060002:"Though I do feel a hint of regret."
                # talk:117060003:"Lady Leda, honourable Ansbach, and warriors like you, are all of a special breed."
                # talk:117060004:"How glorious it would have been, had we met in battle as sworn enemies."
                assert t417002101_x30(text2=117060000, flag11=2046429369, mode4=1)
        elif call.Done():
            """State 10"""
            """State 23"""
            pass
    else:
        """State 12"""
        pass
    """State 34"""
    return 0

def t417002101_x50():
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:24170000:"What do you intend to look into?"
    AddTalkListData(1, 24170000, 2046429374)
    # action:24170001:"What if you become our enemy?"
    AddTalkListData(2, 24170001, 2046429368)
    # action:24170002:"Leave"
    AddTalkListData(3, 24170002, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,10"""
        return 1
    elif GetTalkListEntryResult() == 2:
        """State 6,11"""
        return 2
    elif GetTalkListEntryResult() == 3:
        """State 7,12"""
        return 3
    else:
        """State 8,13"""
        return 4
    """Unused"""
    """State 9"""
    return 0

def t417002101_x51():
    """State 0,1"""
    if not GetEventFlag(21019360):
        """State 7,15"""
        # talk:117080000:"Oh. Hello."
        # talk:117080001:"I'm afraid I'm busy."
        # talk:117080002:"...A curse upon my lack of foresight."
        # talk:117080003:"I should have asked Ansbach to impart his knowledge when I had the chance."
        assert t417002101_x30(text2=117080000, flag11=21019360, mode4=1)
        """State 14"""
        SetEventFlag(21019356, FlagState.On)
    else:
        """State 8,16"""
        # talk:117081000:"I'm afraid I'm busy."
        # talk:117081001:"Truly, I should have asked Ansbach to impart his knowledge when I had the chance."
        assert t417002101_x30(text2=117081000, flag11=21019361, mode4=1)
    """State 4,2"""
    # goods:2008015:Letter for Freyja
    if ComparePlayerInventoryNumber(ItemType.Goods, 2008015, CompareType.GreaterOrEqual, 1, False):
        """State 9,18"""
        # action:24170003:"Pass on Letter for Freyja"
        # action:24170004:"Leave"
        call = t417002101_x36(action1=24170003, action2=24170004)
        if call.Get() == 0:
            """State 10,17"""
            # talk:117090000:"From Sir Ansbach, to me?"
            # talk:117090001:"What on earth could it..."
            # talk:117090002:"Oh...? Hmm...?"
            # talk:117090003:"Yes, of course, I see."
            # talk:117090004:"As the festival of war concluded, General Radahn's soul met an honourable end."
            # talk:117090005:"But Kindly Miquella wishes to revive it."
            # talk:117090006:"...Which is fine by me."
            # talk:117090007:"I know it would pain old Jerren, but war has always suited General Radahn best."
            # talk:117090008:"And certainly far more than any honourable death."
            # talk:117090009:"Endless war to invigorate the soul."
            # talk:117090010:"As befits General Radahn, the great lion."
            assert t417002101_x30(text2=117090000, flag11=21019363, mode4=1)
            """State 12"""
            SetEventFlag(21019371, FlagState.On)
            """State 6"""
            SetEventFlag(4891, FlagState.On)
            """State 13"""
            # goods:2008015:Letter for Freyja
            PlayerEquipmentQuantityChange(ItemType.Goods, 2008015, -1)
        elif call.Done():
            """State 3"""
            """State 11"""
            pass
    else:
        """State 5"""
        pass
    """State 19"""
    return 0

def t417002101_x52():
    """State 0,1"""
    if not GetEventFlag(21019365):
        """State 3,6"""
        # talk:117100000:"Thank you. Now I've finally cast off my misgivings."
        # talk:117100001:"Give my regards to honourable Ansbach."
        # talk:117100002:"Tell him if we should meet in battle,"
        # talk:117100003:"to face your bow would be fine enough, but to face your blade would be an honour."
        assert t417002101_x30(text2=117100000, flag11=21019365, mode4=1)
        """State 2"""
        SetEventFlag(21019370, FlagState.On)
        """State 9"""
        # lot:106000:Golden Lion Shield
        assert t417002101_x3(lot1=106000)
    elif GetEventFlag(2046429370) and GetEventFlag(21019365):
        """State 4,7"""
        # talk:117110000:"Brave warrior. Perhaps next time we, too, will meet on the battlefield."
        assert t417002101_x30(text2=117110000, flag11=21019366, mode4=1)
    elif GetEventFlag(21019365) and not GetEventFlag(2046429370):
        """State 5,8"""
        # talk:117111000:"All that remains is the fight. For our Kind Miquella."
        assert t417002101_x30(text2=117111000, flag11=21019366, mode4=1)
    """State 10"""
    return 0

def t417002101_x53():
    """State 0"""
    while True:
        """State 18"""
        # actionbutton:6000:"Talk"
        call = t417002101_x0(actionbutton1=6000, flag7=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000,
                             flag6=6000)
        if call.Done():
            break
        elif (not GetEventFlag(21012735) and not GetEventFlag(21012733) and not GetEventFlag(21012734) and GetDistanceToPlayer()
              < 30 and GetEventFlag(4420) and not GetEventFlag(21019356) and GetEventFlag(21012785) and not GetEventFlag(21019378)):
            pass
        elif not GetEventFlag(21012735) and GetEventFlag(21012733) and not GetEventFlag(21012734) and CheckSpecificPersonTalkHasEnded(0):
            Goto('L0')
        elif (not GetEventFlag(21012735) and not GetEventFlag(21012733) and not GetEventFlag(21012734) and GetDistanceToPlayer()
              < 30 and GetEventFlag(4420) and not GetEventFlag(21012732) and GetEventFlag(21012785) and not GetEventFlag(21019378)):
            Goto('L1')
        """State 1,17"""
        SetEventFlag(21012733, FlagState.On)
        """State 2"""
        if not GetEventFlag(21019355):
            """State 3,6"""
            SetEventFlag(21019355, FlagState.On)
            """State 19"""
            # talk:117070000:"Hmm, let me see..."
            # talk:117070001:"Fickle, fidgety little letters."
            # talk:117070002:"I should wipe you clean off the page."
            assert t417002101_x31(text1=117070000, mode3=1)
            """State 11"""
            if CheckSpecificPersonTalkHasEnded(0):
                pass
            elif GetDistanceToPlayer() > 30.1:
                """State 13"""
                pass
            """State 12"""
            continue
        else:
            """State 4,16"""
            SetEventFlag(21012732, FlagState.Off)
            """State 7"""
            SetEventFlag(21019356, FlagState.On)
            """State 20"""
            # talk:117071000:"Ahh... Now, now, Freyja. Don't let it rile you up."
            # talk:117071001:"Take it slow, take it slow."
            assert t417002101_x31(text1=117071000, mode3=1)
            continue
        """State 10"""
        Label('L0')
        """State 22"""
        assert t417002101_x37(flag1=21012733, flag2=21012734)
        continue
        """State 14"""
        Label('L1')
        """State 15"""
        SetEventFlag(21012733, FlagState.On)
        """State 5,9"""
        SetEventFlag(21012736, FlagState.On)
        """State 8"""
        SetEventFlag(21019357, FlagState.On)
        """State 21"""
        # talk:117072000:"By my lord..."
        # talk:117072001:"Will I ever make sense of this jumble?"
        assert t417002101_x31(text1=117072000, mode3=1)
    """State 23"""
    return 0

def t417002101_x54():
    """State 0,2"""
    assert t417002101_x32()
    """State 1"""
    SetEventFlag(21012737, FlagState.Off)
    """State 3"""
    return 0

def t417002101_x55():
    """State 0,1"""
    if not GetEventFlag(2046429371):
        """State 3,10"""
        # talk:117021000:"Ah, Lady Leda spoke of you."
        # talk:117021001:"You're that Tarnished. Guided here by Kindly Miquella. Weren't we all."
        # talk:117021002:"I am Freyja. I once fought alongside General Radahn."
        # talk:117021003:"You demonstrated great valour in battle."
        # talk:117021004:"It heartens me, that another warrior stands among us. Among the beckoned."
        assert t417002101_x30(text2=117021000, flag11=2046429360, mode4=1)
        """State 2"""
        SetEventFlag(2046429371, FlagState.On)
    elif not GetEventFlag(2046429360):
        """State 4,11"""
        # talk:117020000:"Ah, well met."
        # talk:117020001:"That was a fine battle indeed."
        # talk:117020002:"It heartens me, that another warrior stands among us. Among the beckoned."
        assert t417002101_x30(text2=117020000, flag11=2046429360, mode4=1)
    else:
        """State 5,13"""
        # talk:117032000:"May we meet again on the battlefield, brave warrior."
        assert t417002101_x30(text2=117032000, flag11=2046429361, mode4=1)
    """State 8,12"""
    # action:24170007:"Ask about the damage to her helm"
    # action:24170008:"Leave"
    call = t417002101_x36(action1=24170007, action2=24170008)
    if call.Get() == 0:
        """State 6,14"""
        # talk:117030000:"Long ago, I was stricken by scarlet rot in the Swamp of Aeonia."
        # talk:117030001:"Immobile, feverish, and in great pain, I was entirely resigned to death."
        # talk:117030002:"I was left behind, and only Kindly Miquella was good enough to seek me out."
        # talk:117030003:"My wound was swollen and festering—exuding a most pungent odour—"
        # talk:117030004:"and yet he drained the poison from it."
        # talk:117030005:"...Despite my wretched visage."
        # talk:117030006:"Now, I consider this wound my compass."
        assert t417002101_x30(text2=117030000, flag11=2046429363, mode4=1)
    elif call.Done():
        """State 7"""
        """State 9"""
        pass
    """State 15"""
    return 0

def t417002101_x56():
    """State 0,7"""
    # talk:117031000:"Let us both take Kindly Miquella's guidance to heart."
    # talk:117031001:"May we meet again on the battlefield, brave warrior."
    assert t417002101_x30(text2=117031000, flag11=2046429362, mode4=1)
    """State 1"""
    if not GetEventFlag(2046429364):
        """State 2,9"""
        call = t417002101_x58()
        if call.Get() == 1:
            """State 4"""
            pass
        elif call.Get() == 2:
            """State 6"""
            pass
        elif call.Done():
            """State 5"""
            Goto('L0')
        """State 8"""
        # talk:117035000:"Do you wonder why the eternally dour fellow keeps his distance?"
        # talk:117035001:"He's one of the tower's hornsent."
        # talk:117035002:"I can only assume he fights for his own reasons, and carries his own burdens."
        # talk:117035003:"But we needn't concern ourselves with his affairs."
        # talk:117035004:"He, too, was charmed by Kindly Miquella, and guided here."
        # talk:117035005:"And that makes us allies."
        # talk:117035006:"We're not gods, you and I. Even if we did manage to dig up the secrets of his past..."
        # talk:117035007:"I doubt our meddling could ever amount to much."
        assert t417002101_x30(text2=117035000, flag11=2046429364, mode4=1)
    else:
        """State 3"""
        pass
    """State 10"""
    Label('L0')
    return 0

def t417002101_x57():
    """State 0,4"""
    SetEventFlag(21012783, FlagState.Off)
    """State 1"""
    SetEventFlag(21012781, FlagState.On)
    """State 2"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 3"""
    SetEventFlag(21012781, FlagState.Off)
    """State 5"""
    return 0

def t417002101_x58():
    """State 0,9"""
    if GetEventFlag(4365):
        """State 10,12"""
        SetEventFlag(2046422721, FlagState.On)
        """State 15"""
        SetEventFlag(2046422722, FlagState.Off)
    else:
        """State 11,14"""
        SetEventFlag(2046422722, FlagState.On)
        """State 13"""
        SetEventFlag(2046422721, FlagState.Off)
    """State 16,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:24170005:"Ask about that other man"
    AddTalkListData(1, 24170005, 2046422721)
    # action:24170009:"Ask about the missing man"
    AddTalkListData(2, 24170009, 2046422722)
    # action:24170006:"Leave"
    AddTalkListData(3, 24170006, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,18"""
        return 1
    elif GetTalkListEntryResult() == 2:
        """State 6,19"""
        return 2
    elif GetTalkListEntryResult() == 3:
        """State 7,20"""
        return 3
    else:
        """State 8,21"""
        return 4
    """Unused"""
    """State 17"""
    return 0

