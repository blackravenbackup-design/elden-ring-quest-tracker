# -*- coding: utf-8 -*-
def t404102800_1():
    """State 0,11"""
    Label('L0')
    # actionbutton:6000:"Talk"
    t404102800_x4(flag4=28000800, flag5=6001, flag6=6001, val1=5, val2=100, val3=115, val4=10, val5=12, actionbutton1=6000,
                  flag7=6000, flag8=6000, flag9=6000, flag10=6000, flag11=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()
    """Unused"""
    """State 1"""
    Label('L1')
    assert GetEventFlag(28002805)
    Goto('L5')
    """State 2"""
    Label('L2')
    if not GetEventFlag(28002700):
        pass
    else:
        Goto('L3')
    """State 3"""
    Goto('L0')
    """State 4"""
    Label('L3')
    """State 5"""
    if not IsClientPlayer():
        pass
    else:
        Goto('L4')
    """State 6,7"""
    SetEventFlag(28009205, FlagState.On)
    Goto('L6')
    """State 8"""
    Label('L4')
    Goto('L0')
    """State 9"""
    Label('L5')
    assert GetCurrentStateElapsedFrames() > 1
    Goto('L2')
    """State 10"""
    assert not GetEventFlag(28002805)
    Goto('L1')
    """State 12"""
    Label('L6')
    # talk:104040002:"The depths of your foolishness!"
    assert t404102800_x34(flag3=28002701, text2=104040002)
    Goto('L0')

def t404102800_1102():
    """State 0,2,3"""
    t404102800_x33()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t404102800_x0(actionbutton1=6000, flag8=6000, flag12=6000, flag13=6000, flag14=6000, flag15=6000, flag7=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag8) or GetEventFlag(flag12) or GetEventFlag(flag13) or GetEventFlag(flag14) or
                GetEventFlag(flag15))
        """State 4"""
        assert not GetEventFlag(flag7)
        """State 2"""
        if (GetEventFlag(flag7) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag8) and not GetEventFlag(flag12) and not GetEventFlag(flag13)
            and not GetEventFlag(flag14) and not GetEventFlag(flag15))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t404102800_x1():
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

def t404102800_x2(val2=100, val3=115):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t404102800_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t404102800_x1()
    else:
        """State 4,7"""
        call = t404102800_x30()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t404102800_x1()
    """State 9"""
    return 0

def t404102800_x3():
    """State 0,1"""
    assert t404102800_x1()
    """State 2"""
    return 0

def t404102800_x4(flag4=28000800, flag5=6001, flag6=6001, val1=5, val2=100, val3=115, val4=10, val5=12, actionbutton1=6000,
                  flag7=6000, flag8=6000, flag9=6000, flag10=6000, flag11=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t404102800_x21(flag4=flag4, flag5=flag5, flag6=flag6, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10,
                              flag11=flag11, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t404102800_x20()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t404102800_x5(val1=5, val2=100, val3=115, val4=10, val5=12, actionbutton1=6000, flag7=6000, flag8=6000, flag9=6000,
                  flag10=6000, flag11=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t404102800_x8(actionbutton1=actionbutton1, flag7=flag7, flag8=flag8, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t404102800_x12(val1=val1, z1=z1)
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
            call = t404102800_x14(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t404102800_x25() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t404102800_x10(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t404102800_x6(val2=100, val3=115):
    """State 0,1"""
    call = t404102800_x16(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t404102800_x2(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t404102800_x7(flag4=28000800, val2=100, val3=115):
    """State 0,8"""
    assert t404102800_x32()
    """State 1"""
    if GetEventFlag(flag4):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t404102800_x19()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t404102800_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t404102800_x8(actionbutton1=6000, flag7=6000, flag8=6000, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t404102800_x9(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t404102800_x0(actionbutton1=actionbutton1, flag8=flag8, flag12=6000, flag13=6000, flag14=6000,
                flag15=6000, flag7=flag7))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t404102800_x9(machine1=_, val6=_):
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

def t404102800_x10(val2=100, val3=115):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t404102800_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t404102800_x11()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t404102800_x26()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t404102800_x11():
    """State 0,1"""
    assert t404102800_x9(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t404102800_x12(val1=5, z1=1):
    """State 0,2"""
    assert t404102800_x22()
    """State 1"""
    call = t404102800_x13()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t404102800_x24()
    """State 4"""
    return 0

def t404102800_x13():
    """State 0,1"""
    assert t404102800_x9(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t404102800_x14(val5=12):
    """State 0,1"""
    call = t404102800_x15()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t404102800_x25()
    """State 3"""
    return 0

def t404102800_x15():
    """State 0,1"""
    assert t404102800_x9(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t404102800_x16(val2=100, val3=115):
    """State 0,5"""
    assert t404102800_x32()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t404102800_x17()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t404102800_x27()
    """Unused"""
    """State 6"""
    return 0

def t404102800_x17():
    """State 0,2"""
    call = t404102800_x9(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t404102800_x18():
    """State 0,1"""
    assert t404102800_x9(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t404102800_x19():
    """State 0,1"""
    assert t404102800_x9(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t404102800_x20():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t404102800_x21(flag4=28000800, flag5=6001, flag6=6001, val1=5, val2=100, val3=115, val4=10, val5=12, actionbutton1=6000,
                   flag7=6000, flag8=6000, flag9=6000, flag10=6000, flag11=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t404102800_x5(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10, flag11=flag11, z1=z1, z2=z2,
                             z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag4):
            """State 3"""
            Label('L0')
            call = t404102800_x7(flag4=flag4, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag4):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag5) or GetEventFlag(flag6):
            """State 2"""
            call = t404102800_x6(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag4):
                Goto('L0')
            elif not GetEventFlag(flag5) and not GetEventFlag(flag6):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t404102800_x31() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t404102800_x22():
    """State 0,1"""
    assert t404102800_x23()
    """State 2"""
    return 0

def t404102800_x23():
    """State 0,1"""
    assert t404102800_x9(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t404102800_x24():
    """State 0,1"""
    call = t404102800_x9(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t404102800_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t404102800_x25():
    """State 0,1"""
    call = t404102800_x9(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t404102800_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t404102800_x26():
    """State 0,1"""
    call = t404102800_x9(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t404102800_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t404102800_x27():
    """State 0,1"""
    call = t404102800_x9(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t404102800_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t404102800_x28(text1=_, mode3=1):
    """State 0,4"""
    assert t404102800_x29() and CheckSpecificPersonTalkHasEnded(0)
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

def t404102800_x29():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t404102800_x30():
    """State 0,1"""
    assert t404102800_x9(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t404102800_x31():
    """State 0,1"""
    assert t404102800_x1()
    """State 2"""
    return 0

def t404102800_x32():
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

def t404102800_x33():
    """State 0"""
    while True:
        """State 8"""
        if (GetEventFlag(28002814) and not GetEventFlag(28009205)) or GetEventFlag(28002805):
            break
        elif GetEventFlag(28002702) or GetEventFlag(28002703) or GetEventFlag(28002704):
            """State 10,15"""
            call = t404102800_x35()
            def WhilePaused():
                GiveSpEffectToSelf(9625)
            if call.Done():
                pass
            elif (GetEventFlag(28002814) and not GetEventFlag(28009205)) or GetEventFlag(28002805):
                """State 14"""
                break
    """State 9,12"""
    assert GetEventFlag(28002706)
    """State 13,2"""
    if not GetEventFlag(28002701):
        """State 3,5"""
        if not GetEventFlag(28009205):
            """State 6,11"""
            SetEventFlag(28009205, FlagState.On)
        else:
            """State 7"""
            pass
        """State 16"""
        def WhilePaused():
            SetLookAtEntityForTalk(-1, 10000)
        assert t404102800_x38()
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 17"""
    return 0

def t404102800_x34(flag3=28002701, text2=104040002):
    """State 0,1"""
    SetEventFlag(flag3, FlagState.On)
    """State 2"""
    assert t404102800_x28(text1=text2, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    return 0

def t404102800_x35():
    """State 0,1"""
    if GetEventFlag(28002702):
        """State 2,5"""
        # talk:104020000:"Leave now..."
        # talk:104020001:"Come no closer..."
        # talk:104020002:"No closer I say—the madness wells!"
        assert t404102800_x36(flag1=28002702, flag2=28009210, text1=104020000)
    elif GetEventFlag(28002703):
        """State 3,6"""
        # talk:104030000:"Nyaaargh!"
        assert t404102800_x36(flag1=28002703, flag2=28009211, text1=104030000)
    elif GetEventFlag(28002704):
        """State 4,7"""
        # talk:104030010:"Nyaaargh!"
        assert t404102800_x36(flag1=28002704, flag2=28009212, text1=104030010)
    """State 8"""
    return 0

def t404102800_x36(flag1=_, flag2=_, text1=_):
    """State 0,2"""
    call = t404102800_x37(flag1=flag1, flag2=flag2, text1=text1)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 110:
        """State 1,3"""
        assert t404102800_x29()
    """State 4"""
    return 0

def t404102800_x37(flag1=_, flag2=_, text1=_):
    """State 0,2"""
    SetEventFlag(flag1, FlagState.Off)
    """State 1"""
    SetEventFlag(flag2, FlagState.On)
    """State 3"""
    assert t404102800_x28(text1=text1, mode3=1)
    """State 4"""
    return 0

def t404102800_x38():
    """State 0,3"""
    if not GetEventFlag(28002705):
        """State 4,5"""
        SetEventFlag(28002707, FlagState.On)
        """State 6"""
        # talk:104040002:"The depths of your foolishness!"
        call = t404102800_x28(text1=104040002, mode3=1)
        if call.Done() and CheckSpecificPersonTalkHasEnded(0):
            pass
        elif GetEventFlag(28002705) or IsPlayerAttacking():
            """State 1,7"""
            assert t404102800_x29()
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

