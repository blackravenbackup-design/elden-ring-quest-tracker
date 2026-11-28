# -*- coding: utf-8 -*-
def t204101000_1():
    """State 0"""
    while True:
        """State 2"""
        SetUpdateDistance(150)
        # actionbutton:6000:"Talk"
        call = t204101000_x5(flag1=10000850, flag2=6001, flag3=6000, val1=5, val2=150, val3=155, val4=10, val5=12,
                             actionbutton1=6000, flag4=6000, flag5=6000, flag6=6000, flag7=6000, flag8=6000, z1=1,
                             z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1)
        def ExitPause():
            SetUpdateDistance(17)
        assert not GetEventFlag(10002855)
        """State 1"""
        assert GetEventFlag(10002855)

def t204101000_1001():
    """State 0,2,3"""
    assert t204101000_x35()
    """State 1"""
    EndMachine(1001)
    Quit()

def t204101000_1102():
    """State 0,2,3"""
    t204101000_x36()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t204101000_1103():
    """State 0,2,3"""
    assert t204101000_x37()
    """State 1"""
    EndMachine(1103)
    Quit()

def t204101000_x0(actionbutton1=6000, flag5=6000, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag10) or GetEventFlag(flag11) or GetEventFlag(flag12) or
                GetEventFlag(flag13))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag10) and not GetEventFlag(flag11)
            and not GetEventFlag(flag12) and not GetEventFlag(flag13))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t204101000_x1():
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

def t204101000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t204101000_x3(val2=150, val3=155):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t204101000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t204101000_x1()
    else:
        """State 4,7"""
        call = t204101000_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t204101000_x1()
    """State 9"""
    return 0

def t204101000_x4():
    """State 0,1"""
    assert t204101000_x1()
    """State 2"""
    return 0

def t204101000_x5(flag1=10000850, flag2=6001, flag3=6000, val1=5, val2=150, val3=155, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6000, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t204101000_x22(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t204101000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t204101000_x6(val1=5, val2=150, val3=155, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6000, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t204101000_x9(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t204101000_x13(val1=val1, z1=z1)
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
        elif GetEventFlag(flag8):
            Goto('L0')
        elif GetEventFlag(flag6) and not GetEventFlag(flag7) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t204101000_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t204101000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t204101000_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t204101000_x7(val2=150, val3=155):
    """State 0,1"""
    call = t204101000_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t204101000_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t204101000_x8(flag1=10000850, val2=150, val3=155):
    """State 0,8"""
    assert t204101000_x34()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t204101000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t204101000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t204101000_x9(actionbutton1=6000, flag4=6000, flag5=6000, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t204101000_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t204101000_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t204101000_x10(machine1=_, val6=_):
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

def t204101000_x11(val2=150, val3=155):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t204101000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t204101000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t204101000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t204101000_x12():
    """State 0,1"""
    assert t204101000_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t204101000_x13(val1=5, z1=1):
    """State 0,2"""
    assert t204101000_x23()
    """State 1"""
    call = t204101000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t204101000_x25()
    """State 4"""
    return 0

def t204101000_x14():
    """State 0,1"""
    assert t204101000_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t204101000_x15(val5=12):
    """State 0,1"""
    call = t204101000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t204101000_x26()
    """State 3"""
    return 0

def t204101000_x16():
    """State 0,1"""
    assert t204101000_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t204101000_x17(val2=150, val3=155):
    """State 0,5"""
    assert t204101000_x34()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t204101000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t204101000_x28()
    """Unused"""
    """State 6"""
    return 0

def t204101000_x18():
    """State 0,2"""
    call = t204101000_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t204101000_x19():
    """State 0,1"""
    assert t204101000_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t204101000_x20():
    """State 0,1"""
    assert t204101000_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t204101000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t204101000_x22(flag1=10000850, flag2=6001, flag3=6000, val1=5, val2=150, val3=155, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6000, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t204101000_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t204101000_x8(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t204101000_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t204101000_x33() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t204101000_x23():
    """State 0,1"""
    assert t204101000_x24()
    """State 2"""
    return 0

def t204101000_x24():
    """State 0,1"""
    assert t204101000_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t204101000_x25():
    """State 0,1"""
    call = t204101000_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t204101000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t204101000_x26():
    """State 0,1"""
    call = t204101000_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t204101000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t204101000_x27():
    """State 0,1"""
    call = t204101000_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t204101000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t204101000_x28():
    """State 0,1"""
    call = t204101000_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t204101000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t204101000_x29(text2=20480000, flag9=10002703, mode4=1):
    """State 0,5"""
    assert t204101000_x31() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    # talk:20480000:"Well, thou art of passing skill."
    # talk:20480001:"Warrior blood must truly run in thy veins, Tarnished."
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t204101000_x30(text1=_, mode3=1):
    """State 0,4"""
    assert t204101000_x31() and CheckSpecificPersonTalkHasEnded(0)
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

def t204101000_x31():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t204101000_x32():
    """State 0,1"""
    assert t204101000_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t204101000_x33():
    """State 0,1"""
    assert t204101000_x1()
    """State 2"""
    return 0

def t204101000_x34():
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

def t204101000_x35():
    """State 0,1"""
    # talk:20480100:"Put these foolish ambitions to rest."
    assert t204101000_x30(text1=20480100, mode3=1)
    """State 2"""
    return 0

def t204101000_x36():
    """State 0"""
    while True:
        """State 1"""
        assert GetEventFlag(10002852) and not GetEventFlag(10002703)
        """State 2"""
        if not IsMultiplayerInProgress():
            """State 4,5"""
            # talk:20480000:"Well, thou art of passing skill."
            # talk:20480001:"Warrior blood must truly run in thy veins, Tarnished."
            assert t204101000_x29(text2=20480000, flag9=10002703, mode4=1)
        else:
            """State 3,6"""
            # talk:20480000:"Well, thou art of passing skill."
            # talk:20480001:"Warrior blood must truly run in thy veins, Tarnished."
            assert t204101000_x29(text2=20480000, flag9=10002703, mode4=1)
    """Unused"""
    """State 7"""
    return 0

def t204101000_x37():
    """State 0,1"""
    assert GetCurrentStateElapsedTime() > 9.5
    """State 4"""
    # talk:20480200:"I shall remember thee, Tarnished."
    # talk:20480201:"Smould'ring with thy meagre flame."
    # talk:20480202:"Cower in fear. Of the night."
    # talk:20480203:"The hands of the Fell Omen shall brook thee no quarter."
    call = t204101000_x30(text1=20480200, mode3=1)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 145:
        """State 5"""
        assert t204101000_x2()
    """State 3"""
    SetEventFlag(10002705, FlagState.On)
    """State 2"""
    SetUpdateDistance(17)
    """State 6"""
    return 0

