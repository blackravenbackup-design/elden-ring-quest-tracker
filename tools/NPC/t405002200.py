# -*- coding: utf-8 -*-
def t405002200_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t405002200_x5(flag4=4283, flag5=4281, flag6=4282, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag7=4286, flag8=6001, flag9=6000, flag10=6000, flag11=6000, z2=1, z3=1000000, z4=1000000, z5=1000000,
                  mode1=1, mode2=1)
    Quit()

def t405002200_1000():
    """State 0,2,3"""
    assert t405002200_x34()
    """State 1"""
    EndMachine(1000)
    Quit()

def t405002200_x0(actionbutton1=6000, flag8=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000, flag7=4286):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag8) or GetEventFlag(flag13) or GetEventFlag(flag14) or GetEventFlag(flag15) or
                GetEventFlag(flag16))
        """State 4"""
        assert not GetEventFlag(flag7)
        """State 2"""
        if (GetEventFlag(flag7) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag8) and not GetEventFlag(flag13) and not GetEventFlag(flag14)
            and not GetEventFlag(flag15) and not GetEventFlag(flag16))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t405002200_x1():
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

def t405002200_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t405002200_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t405002200_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t405002200_x1()
    else:
        """State 4,7"""
        call = t405002200_x30()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t405002200_x1()
    """State 9"""
    return 0

def t405002200_x4():
    """State 0,1"""
    assert t405002200_x1()
    """State 2"""
    return 0

def t405002200_x5(flag4=4283, flag5=4281, flag6=4282, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag7=4286, flag8=6001, flag9=6000, flag10=6000, flag11=6000, z2=1, z3=1000000, z4=1000000, z5=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t405002200_x22(flag4=flag4, flag5=flag5, flag6=flag6, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10,
                              flag11=flag11, z2=z2, z3=z3, z4=z4, z5=z5, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t405002200_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t405002200_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag7=4286, flag8=6001, flag9=6000,
                  flag10=6000, flag11=6000, z2=1, z3=1000000, z4=1000000, z5=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t405002200_x9(actionbutton1=actionbutton1, flag7=flag7, flag8=flag8, z3=z3, z4=z4, z5=z5)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t405002200_x13(val1=val1, z2=z2)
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
        elif GetEventFlag(flag11):
            Goto('L0')
        elif GetEventFlag(flag9) and not GetEventFlag(flag10) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t405002200_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t405002200_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t405002200_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t405002200_x7(val2=10, val3=12):
    """State 0,1"""
    call = t405002200_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t405002200_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t405002200_x8(flag4=4283, val2=10, val3=12):
    """State 0,8"""
    assert t405002200_x32()
    """State 1"""
    if GetEventFlag(flag4):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t405002200_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t405002200_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t405002200_x9(actionbutton1=6000, flag7=4286, flag8=6001, z3=1000000, z4=1000000, z5=1000000):
    """State 0,1"""
    call = t405002200_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t405002200_x0(actionbutton1=actionbutton1, flag8=flag8, flag13=6000, flag14=6000, flag15=6000,
                flag16=6000, flag7=flag7))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t405002200_x10(machine1=_, val6=_):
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

def t405002200_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t405002200_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t405002200_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t405002200_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t405002200_x12():
    """State 0,1"""
    assert t405002200_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t405002200_x13(val1=5, z2=1):
    """State 0,2"""
    assert t405002200_x23()
    """State 1"""
    call = t405002200_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t405002200_x25()
    """State 4"""
    return 0

def t405002200_x14():
    """State 0,1"""
    assert t405002200_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t405002200_x15(val5=12):
    """State 0,1"""
    call = t405002200_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t405002200_x26()
    """State 3"""
    return 0

def t405002200_x16():
    """State 0,1"""
    assert t405002200_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t405002200_x17(val2=10, val3=12):
    """State 0,5"""
    assert t405002200_x32()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t405002200_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t405002200_x28()
    """Unused"""
    """State 6"""
    return 0

def t405002200_x18():
    """State 0,2"""
    call = t405002200_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t405002200_x19():
    """State 0,1"""
    assert t405002200_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t405002200_x20():
    """State 0,1"""
    assert t405002200_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t405002200_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t405002200_x22(flag4=4283, flag5=4281, flag6=4282, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag7=4286, flag8=6001, flag9=6000, flag10=6000, flag11=6000, z2=1, z3=1000000, z4=1000000,
                   z5=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t405002200_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10, flag11=flag11, z2=z2, z3=z3,
                             z4=z4, z5=z5, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag4):
            """State 3"""
            Label('L0')
            call = t405002200_x8(flag4=flag4, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag4):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag5) or GetEventFlag(flag6):
            """State 2"""
            call = t405002200_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag4):
                Goto('L0')
            elif not GetEventFlag(flag5) and not GetEventFlag(flag6):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t405002200_x31() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t405002200_x23():
    """State 0,1"""
    assert t405002200_x24()
    """State 2"""
    return 0

def t405002200_x24():
    """State 0,1"""
    assert t405002200_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t405002200_x25():
    """State 0,1"""
    call = t405002200_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t405002200_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t405002200_x26():
    """State 0,1"""
    call = t405002200_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t405002200_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t405002200_x27():
    """State 0,1"""
    call = t405002200_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t405002200_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t405002200_x28():
    """State 0,1"""
    call = t405002200_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t405002200_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t405002200_x29(text1=_, flag12=_, mode3=1):
    """State 0,5"""
    assert t405002200_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag12, FlagState.On)
    """State 6"""
    return 0

def t405002200_x30():
    """State 0,1"""
    assert t405002200_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t405002200_x31():
    """State 0,1"""
    assert t405002200_x1()
    """State 2"""
    return 0

def t405002200_x32():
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

def t405002200_x33(action1=24050000, action2=24050001):
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:24050000:"Imbibe nectar"
    AddTalkListData(1, action1, -1)
    # action:24050001:"Leave"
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

def t405002200_x34():
    """State 0,1"""
    if GetEventFlag(4285):
        """State 2,10"""
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t405002200_x35()
        """State 11"""
        # action:24050000:"Imbibe nectar"
        # action:24050001:"Leave"
        call = t405002200_x33(action1=24050000, action2=24050001)
        if call.Get() == 0:
            """State 4,7"""
            SetEventFlag(22002710, FlagState.On)
            """State 12"""
            call = t405002200_x36(flag1=22002713, flag2=22009286, flag3=22009285, z1=22000710)
            if call.Done():
                """State 8"""
                assert GetCurrentStateElapsedTime() > 17
                """State 9"""
            elif not GetEventFlag(22002710):
                """State 6"""
                pass
        elif call.Done():
            """State 5"""
            pass
    else:
        """State 3"""
        pass
    """State 13"""
    return 0

def t405002200_x35():
    """State 0,1"""
    if not GetEventFlag(22009255):
        """State 2,8"""
        Label('L0')
        # talk:105010000:"..."
        assert t405002200_x29(text1=105010000, flag12=22009255, mode3=1)
        """State 5"""
        SetEventFlag(22009256, FlagState.Off)
        """State 6"""
        SetEventFlag(22009257, FlagState.Off)
    elif GetEventFlag(22009257):
        """State 7"""
        Goto('L0')
    elif not GetEventFlag(22009256):
        """State 3,9"""
        # talk:105010010:"..."
        assert t405002200_x29(text1=105010010, flag12=22009256, mode3=1)
    else:
        """State 4,10"""
        # talk:105010020:"..."
        assert t405002200_x29(text1=105010020, flag12=22009257, mode3=1)
    """State 11"""
    return 0

def t405002200_x36(flag1=22002713, flag2=22009286, flag3=22009285, z1=22000710):
    """State 0"""
    while True:
        """State 2"""
        if GetEventFlag(flag1):
            """State 8,11"""
            call = t405002200_x38(flag3=flag3)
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
            call = t405002200_x37(z1=z1)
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

def t405002200_x37(z1=22000710):
    """State 0"""
    while True:
        """State 1"""
        def WhilePaused():
            TurnCharacterToFaceEntity(90011, 10000, z1, -1)
        assert GetCurrentStateElapsedFrames() > 1
    """Unused"""
    """State 2"""
    return 0

def t405002200_x38(flag3=22009285):
    """State 0"""
    while True:
        """State 5,3"""
        if GetRelativeAngleBetweenSelfAndPlayer() < 40:
            """State 1,4"""
            SetEventFlag(flag3, FlagState.On)
        else:
            """State 2,6"""
            SetEventFlag(flag3, FlagState.Off)
    """Unused"""
    """State 7"""
    return 0

